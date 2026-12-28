# Receipt contract
JSON object:
- `approved_head`: exact reviewed Git commit SHA; record approval externally in the actual conversation/authorization system, not as a synthetic flag.
- `merged_head`: expected merge commit SHA (or direct approved head if fast-forward).
- `tree_verified`: boolean; true only after checking resulting scope/tree is the approved change.
- `production_sha`: exact canonical deployment source commit.
- `production_status`: READY, BUILDING, ERROR or UNKNOWN.
- `descendant_verified`: optional boolean true only after verifying production is an actual descendant containing approved merge and no unexpected release scope. Not required for exact equality.
- `checks`: array of {name, status} with status success, failure, skipped, cancelled or pending; exact revision and evidence in the accompanying report.
- `source_links`: array of nonempty source URLs or evidence refs.
- `limitations`: array of nonempty strings (may be empty).

Report an exact verified deployment separately from the test gate; failed/pending checks are never all-green. Script verifies internal consistency only; artifacts, SHA ancestry and approval must be independently established.
