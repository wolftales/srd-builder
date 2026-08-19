.PHONY: init lint test format pre-commit ci verify-ci output bundle smoke release-check release-package sync-docs tables monsters equipment spells bump-version

init:
	pip install -e ".[dev]"
	@# macOS: iCloud / Finder may flag site-packages as UF_HIDDEN, which
	@# causes Python 3.14's site.py to skip .pth files (including the
	@# editable install marker). Clear the flag so imports work.
	@if [ -d .venv ] && command -v chflags >/dev/null 2>&1; then \
		chflags -R nohidden .venv; \
	fi
	pre-commit install

lint:
	ruff check .
	ruff format --check .

format:
	ruff format .

test:
	pytest -q -m "not package"

test-all:
	pytest -q

test-package:
	pytest -q -m package

pre-commit:
	pre-commit run --all-files

ci: lint test

# Verify CI will pass (run before pushing)
verify-ci:
	@echo "🔍 Verifying CI checks..."
	@echo "1/7 Checking formatting..."
	@ruff format --check . || (echo "❌ Format errors! Run: make format" && exit 1)
	@echo "2/7 Checking linting..."
	@ruff check . || (echo "❌ Lint errors! Run: ruff check . --fix" && exit 1)
	@echo "3/7 Checking doc-table sync..."
	@python scripts/sync_doc_tables.py --check || (echo "❌ Doc tables drifted! Run: make sync-docs" && exit 1)
	@echo "4/7 Checking generated data dictionary..."
	@python scripts/generate_data_dictionary.py --check || (echo "❌ Data dictionary drifted! Run: python scripts/generate_data_dictionary.py" && exit 1)
	@echo "5/7 Running tests..."
	@pytest -q || (echo "❌ Test failures!" && exit 1)
	@echo "6/7 Validating shipped bundle against schemas (strict)..."
	@python -m srd_builder.utils.validate --ruleset srd_5_1 || (echo "❌ Bundle has schema violations! Inspect with: python -m srd_builder.utils.validate --ruleset srd_5_1 --report-only" && exit 1)
	@echo "7/7 Auditing field population and producer/schema drift..."
	@python scripts/audit_dataset_quality.py --fail-on critical --output dist/data_quality_report.json || (echo "❌ Data quality audit failed! Inspect dist/data_quality_report.json" && exit 1)
	@echo "✅ All CI checks passed! Safe to push."

# Development build (data only, fast)
output:
	@echo "Building data files only..."
	python -m srd_builder.build --ruleset srd_5_1 --out dist
	@echo "✓ Build complete. Run 'make smoke' to validate."

# Production build (complete bundle)
bundle:
	@echo "Building complete bundle..."
	@python scripts/generate_data_dictionary.py
	python -m srd_builder.build --ruleset srd_5_1 --out dist --bundle
	@python scripts/sync_doc_tables.py
	@# Reassemble after synchronization so copied docs and the adjacent tree
	@# fingerprint describe the same final bundle.
	python -m srd_builder.build --ruleset srd_5_1 --out dist --bundle
	@echo "✓ Bundle complete. Run 'make smoke MODE=bundle' to validate."

# Quick validation (item counts + optional bundle structure)
smoke:
	@./scripts/smoke.sh srd_5_1 dist $(MODE)

# Deterministic validation (hash comparison + item counts)
release-check:
	@./scripts/release_check.sh srd_5_1 dist

# Canonical producer archive: deterministic bundle + adjacent build report.
release-package:
	@python scripts/package_release.py --dist dist

# Sync doc count/schema tables from dist/srd_5_1/meta.json (idempotent)
sync-docs:
	@python scripts/sync_doc_tables.py

tables:
	python -m srd_builder.build --ruleset srd_5_1 --out dist --tables-only --bundle

monsters:
	python -m srd_builder.build --ruleset srd_5_1 --out dist --monsters-only --bundle

equipment:
	python -m srd_builder.build --ruleset srd_5_1 --out dist --equipment-only --bundle

spells:
	python -m srd_builder.build --ruleset srd_5_1 --out dist --spells-only --bundle

bump-version:
	@if [ -z "$(VERSION)" ]; then \
		echo "Usage: make bump-version VERSION=0.6.5"; \
		exit 1; \
	fi
	python scripts/bump_version.py $(VERSION)
