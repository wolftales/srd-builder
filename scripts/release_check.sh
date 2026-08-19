#!/usr/bin/env bash
# Deterministic build verification with item count validation
set -euo pipefail

RULESET=${1:-srd_5_1}
OUT_DIR=${2:-dist}

export PYTHONPATH="src${PYTHONPATH:+:${PYTHONPATH}}"

python -m srd_builder.build --ruleset "${RULESET}" --out "${OUT_DIR}" >/dev/null
python -m srd_builder.utils.validate --ruleset "${RULESET}" >/dev/null
python scripts/audit_dataset_quality.py --dist "${OUT_DIR}/${RULESET}" --fail-on critical >/dev/null

# Support both flat structure and data/ subdirectory
if [[ -d "${OUT_DIR}/${RULESET}" ]]; then
  DATA_DIR="${OUT_DIR}/${RULESET}"
elif [[ -d "${OUT_DIR}/${RULESET}/data" ]]; then
  DATA_DIR="${OUT_DIR}/${RULESET}/data"
else
  echo "Expected dataset directory at ${OUT_DIR}/${RULESET}" >&2
  exit 1
fi

# Hash comparison (determinism check). As of v0.38.0 build_report.json lives
# alongside the bundle (not inside it), so the dataset directory is already
# clean — every JSON in here is part of the deterministic envelope.
hash_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

FILES=()
while IFS= read -r file; do
  FILES[${#FILES[@]}]="${file}"
done < <(find "${DATA_DIR}" -maxdepth 1 -name '*.json' | sort)

HASHES=()
for index in "${!FILES[@]}"; do
  HASHES[${index}]=$(hash_file "${FILES[${index}]}")
done

python -m srd_builder.build --ruleset "${RULESET}" --out "${OUT_DIR}" >/dev/null

for index in "${!FILES[@]}"; do
  file=${FILES[${index}]}
  new_hash=$(hash_file "${file}")
  if [[ "${HASHES[${index}]}" != "${new_hash}" ]]; then
    echo "Hash mismatch for ${file}" >&2
    exit 1
  fi
done

# Timestamp check
if command -v rg &> /dev/null; then
  if rg --regexp '"timestamp(_utc)?"[[:space:]]*:' -- "${FILES[@]}" >/dev/null 2>&1; then
    echo "Timestamp fields found in deterministic data files." >&2
    exit 1
  fi
fi

# Item count validation (if jq available)
if command -v jq &> /dev/null; then
  # AUTO-SYNC:check:expected START
  EXPECTED_FILES=(
    "ability_scores.json"
    "classes.json"
    "conditions.json"
    "damage_types.json"
    "diseases.json"
    "equipment.json"
    "features.json"
    "lineages.json"
    "magic_items.json"
    "monsters.json"
    "poisons.json"
    "rules.json"
    "skills.json"
    "spells.json"
    "tables.json"
    "weapon_properties.json"
  )
  EXPECTED_COUNTS=(
    6
    12
    15
    13
    3
    259
    245
    13
    240
    317
    14
    168
    18
    319
    44
    11
  )
  # AUTO-SYNC:check:expected END

  for index in "${!EXPECTED_FILES[@]}"; do
    file=${EXPECTED_FILES[${index}]}
    if [[ -f "${DATA_DIR}/${file}" ]]; then
      actual=$(jq ".items | length" "${DATA_DIR}/${file}" 2>/dev/null || echo "0")
      expected=${EXPECTED_COUNTS[${index}]}
      if [[ ${actual} -ne ${expected} ]]; then
        echo "Item count mismatch in ${file}: expected ${expected}, found ${actual}" >&2
        exit 1
      fi
    fi
  done
fi

# Shipped documentation must be byte-identical to its source after bundle
# assembly. This catches build ordering that synchronizes only the source copy.
EXPECTED_DOCS=(COMPATIBILITY.md DATA_DICTIONARY.md SCHEMAS.md)
for doc in "${EXPECTED_DOCS[@]}"; do
  source_doc="docs/${doc}"
  shipped_doc="${DATA_DIR}/docs/${doc}"
  if [[ ! -f "${shipped_doc}" ]]; then
    echo "Missing shipped documentation: ${shipped_doc}" >&2
    exit 1
  fi
  if ! cmp -s "${source_doc}" "${shipped_doc}"; then
    echo "Shipped documentation differs from source: ${doc}" >&2
    exit 1
  fi
done

# Known-truths gate: pins hand-curated field values on specific records so
# silent parser drift (e.g., "Fireball is now level 4") fails the release.
# Skipped in CI by design (no PDF -> no build -> no dist); enforced here.
pytest tests/test_known_truths.py -q

echo "Release check passed for ${RULESET} in ${OUT_DIR}."
