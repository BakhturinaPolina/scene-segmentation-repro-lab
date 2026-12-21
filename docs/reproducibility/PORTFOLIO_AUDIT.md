# Public release audit

Removed 26 tracked files from the current tree, including raw review payloads, pilot predictions, job metadata and local agent instructions. Aggregate summaries and schemas remain. Preserve authorized local copies before pulling. Git history is not rewritten. Removed paths:

- `.cursor/rules/research-logging.mdc`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/command.txt`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/config.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/results.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/review.jsonl`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/review_simple.csv`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/review_simple.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/de_for_review/review_simple_human_label.csv`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/command.txt`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/config.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/results.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/review.jsonl`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/review_simple.csv`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/review_simple.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/en_for_review/review_simple_human_label.csv`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/command.txt`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/config.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/results.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/review.jsonl`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/review_simple.csv`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/review_simple.json`
- `outputs/review/packages/prompting_rawtxt_nonfree_familyB_reasoning-off_2026-05-16/ru_for_review/review_simple_human_label.csv`
- `outputs/runs/dprose_batch/2026-06-20-dprose-batch-pilot-2048/job_meta.json`
- `outputs/runs/dprose_batch/2026-06-20-dprose-batch-pilot-2048/predictions.jsonl`
- `outputs/runs/dprose_batch/2026-06-20-dprose-batch-pilot-2048/predictions_readable.csv`
- `rule.md`

The exporter now requires one-based consecutive gold/workbook indices and zero-based prediction indices, matching text, valid labels and successful parsing. It rejects missing rows rather than silently imputing NOBORDER. Historical exports are unchanged; regenerate from authorized raw inputs. Tests and CI execution still need verification. The boundary audit remains authoritative for diagnostic scores; no historical ranking has been recomputed. Full HTML, documents, manifests and research logs still require disclosure review. Existing license applies to original software, not third-party texts.

Added five synthetic exporter regression tests and a CPU CI workflow for the boundary evaluator and exporter. The workflow also scans tracked text for common credential and privacy patterns and checks Python syntax. It does not certify copyright clearance or scan binary files/history. CI has not yet been observed completing. Historical research logs and plans remain at original paths pending dependency and disclosure review.

## CI and scientific follow-up

Run 50897203138 succeeded: 10 boundary tests and 5 exporter tests. No credential pattern triggered failure. Local-path warnings remain in historical configs, logs and runners. 8 reproduction metadata files had home-directory usernames redacted; these are historical records, not runnable configurations. The HTML already distinguishes historical rankings, sampled STSS protocols and unlabelled production. Its opening corpus counts and annotated-text counts were checked against saved evidence. Production summary confirms 327/120369, estimated USD 514, median per-book BORDER 24%, average short-scene share 54%, and 40 neighbour patches. These are documentation checks, not independent recalculation. Full disclosure review and link validation remain outstanding.
