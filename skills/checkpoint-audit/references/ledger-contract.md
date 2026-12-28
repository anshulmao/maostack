# JSON ledger contract

Top-level object: `checkpoint` (nonempty immutable commit/build identifier), `cases` (array), `findings` (array), `limitations` (array of nonempty strings).

Each case: `id`, `surface`, `setup`, `expected`, `observed`, `environment`, `status` (pass/fail/blocked/not_run), and `evidence` (array of artifact pointers or concise observations). Only executed pass/fail cases count as completed coverage, and both need evidence. Use stable case IDs.

Each finding: `id`, `priority` (P0/P1/P2/P3), `confidence` (high/medium/low), `classification` (confirmed_user_path/confirmed_test_artifact/hypothesis), `impact`, `repro` (ordered array), `expected`, `observed`, `case_ids` (linked cases), `evidence` (array), `patch_direction`, `acceptance_test`, `owner_lane`. Confirmed findings require evidence and an executed case; hypotheses may reference blocked cases. Use exact source refs and non-sensitive evidence pointers, not secrets or raw private payloads.
