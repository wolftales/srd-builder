# Meta Structure Alignment

**Note**: This document was created during collaboration with a downstream consumer project that helped define the metadata structure. That project originated the need for a clean, extensible SRD extractor for programmatic access.

## Historical Context - Issues Identified

### 1. **raw/meta.json** is Minimal
**Ours:**
```json
{
  "pdf_sha256": "2504d2a0abb..."
}
```

**Blackmoor's:**
```json
{
  "version": "5.1",
  "source": "SRD_CC_v5.1",
  "format_version": "v0.4.0",
  "license": { ... },
  "build": { ... },
  "page_index": { ... },
  "terminology": { ... },
  "files": { ... },
  "extraction_status": { ... }
}
```

### 2. **Directory Confusion**
- `raw/` currently holds BOTH inputs (PDF) AND intermediates (monsters_raw.json, extracted/)
- Should be: `raw/` = inputs only, intermediate files elsewhere

### 3. **Missing Top-Level Metadata**
- No license information
- No page index (equipment pages 51-62, spells 103-250, etc.)
- No file manifest
- No extraction status tracking

## Proposed Structure

```
rulesets/srd_5_1/
├── raw/                          # INPUTS ONLY
│   ├── *.pdf                     # Source PDF (any name)
│   └── meta.json                 # RICH metadata (matches Blackmoor)
│
├── extracted/                    # NEW: Intermediate extraction files
│   └── monsters_raw.json         # Raw PDF extraction output
│
└── (processed in-memory)         # parse → postprocess → index
```

Then output to:
```
dist/srd_5_1/
├── meta.json                     # Top-level metadata (matches Blackmoor)
├── build_report.json             # Build-specific info
└── data/
    ├── monsters.json
    ├── equipment.json (future)
    ├── spells.json (future)
    └── index.json
```

## Key Alignments Needed

### 1. **Adopt Blackmoor's meta.json Structure**
```json
{
  "version": "5.1",
  "source": "SRD_CC_v5.1",
  "format_version": "v0.4.1",
  "license": {
    "type": "CC-BY-4.0",
    "url": "https://creativecommons.org/licenses/by/4.0/legalcode",
    "attribution": "...",
    "conversion_note": "Converted by srd-builder (https://github.com/wolftales/srd-builder)"
  },
  "build": {
    "extracted_at": "2025-10-30T15:30:00Z",
    "extractor_version": "v0.4.1",
    "pdf_hash": "sha256:..."
  },
  "page_index": {
    "license": { "start": 1, "end": 1 },
    "races": { "start": 2, "end": 9 },
    "classes": { "start": 10, "end": 45 },
    "equipment": { "start": 51, "end": 62 },
    "spells": { "start": 103, "end": 250 },
    "monsters": { "start": 261, "end": 394 }
  },
  "files": {
    "meta": "meta.json",
    "index": "index.json",
    "monsters": "monsters.json",
    "equipment": "equipment.json",
    ...
  },
  "extraction_status": {
    "meta": "complete",
    "monsters": "complete",
    "equipment": "pending",
    ...
  }
}
```

### 2. **Move Intermediate Files**
- `raw/extracted/` → `extracted/` (sibling to raw/)
- `raw/monsters_raw.json` → `extracted/monsters_raw.json`
- Keep `raw/` clean for source inputs only

### 3. **Update index.json**
- Move top-level metadata to `meta.json`
- Keep `index.json` focused on lookups only
- Add `stats` section like Blackmoor

### 4. **Terminology Aliases**
- Add `terminology.aliases` for "races" → "lineages"
- Future-proof naming conventions

## Benefits

1. **Consumer Integration**: Drop-in replacement for downstream consumers
2. **Clear Separation**: Inputs vs intermediates vs outputs
3. **Extensibility**: Page index ready for equipment/spells/etc.
4. **Status Tracking**: Know what's extracted vs pending
5. **License Compliance**: Proper CC-BY-4.0 attribution

## Migration Plan

1. Update `build.py` to generate rich `meta.json`
2. Move `extracted/` out of `raw/`
3. Split metadata out of `index.json`
4. Add license info
5. Add page index for all content types
6. Update validation to check new structure

## Questions

1. Should we keep backward compatibility with old structure?
2. Migrate existing `raw/meta.json` or start fresh?
3. Copy Blackmoor's exact field names or adapt slightly?
