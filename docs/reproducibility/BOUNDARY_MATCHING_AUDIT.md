# One-to-one boundary evaluation and export alignment audit

Date: 2026-12-09. Follow-up to [EXPERIMENT_AUDIT.md](EXPERIMENT_AUDIT.md). Status: scorer tested on synthetic inputs; Drive export diagnostics recalculated; raw run predictions still required for final benchmark ranking.

## Metric

A prediction can match at most one gold boundary and vice versa, within tolerance t in original sentence positions. Maximize the number M of matched pairs, not minimize displacement. Precision = M / P, recall = M / G, F1 = 2M / (G + P). Zero denominators yield zero. No matching across documents. The earliest-compatible sorted two-pointer algorithm is maximum-cardinality by exchange argument; runtime after sorting is linear in G + P. Legacy counts are retained as a distinct historical metric, not replaced. At t=0 scores agree for valid unique positions. Initial document boundary inclusion and exclusion are both reported; macro is unweighted document averaging and micro pools counts.

New module: [boundary_matching.py](../../src/eval/boundary_matching.py). The offline CLI accepts complete synchronous review JSONL paired with prepared gold CSV, or a full Gemini Batch JSONL plus its Excel manifest. Explicit index bases; exact whitespace-normalized text matching; duplicate, missing, invalid and out-of-range positions rejected; parse failure rejected unless explicitly allowed and counted. No API credentials, model calls, raw texts in results, or added dependencies. Stratified/partial and unlabelled production scoring are deliberately out of scope. A gold CSV missing its final rows cannot be detected from the synchronous pair alone if both files share the same truncation; verify expected document length against the manifest before using results. Batch mode checks manifest counts.

Test command (10 tests passed in isolated Python checkout, including exhaustive 64 x 64 x 4 = 16,384 cases against dynamic programming):

    python -m unittest discover -s tests -p test_boundary_matching.py -v

Synchronous use (substitute actual local paths):

    python -m src.eval.boundary_matching --pair Gaensemagd path/to/gold.csv path/to/review.jsonl --pair Kleist path/to/gold.csv path/to/review.jsonl --out outputs/analysis/model_rescore.json

Batch use (substitute actual saved run path):

    python -m src.eval.boundary_matching --batch-manifest data/manifests/excel_batch.json --batch-jsonl path/to/predictions.jsonl --out outputs/analysis/batch_rescore.json

If a run intentionally used fallback predictions after parse failure, rerun with --allow-parse-failures and retain the count; this is not equivalent to valid model responses.

## Drive evidence (no raw text, label positions or private links published)

Read two original sentence-level workbooks (Gaensemagd_sentence level.xlsx and Kleist_sentence level.xlsx), plus Gaensemagd_with_predictions.xlsx and two identical-label copies of Kleist_with_predictions.xlsx. Verified 71 and 245 consecutive 1-based sentence IDs, 7 and 14 gold boundaries, no malformed CSV rows or unknown labels, and exact agreement of gold positions with scene changes in the original workbooks. A predicted label in a derived workbook is not proof of a valid raw response. Run identity not independently established.

| Export as stored | Gold | Pred | Exact F1 | Legacy F1 t=3 | One-to-one F1 t=3 |
|---|---:|---:|---:|---:|---:|
| Gaensemagd | 7 | 15 | 0.454545 | 0.777778 | 0.636364 |
| Kleist | 14 | 33 | 0.212766 | 0.700000 | 0.553191 |
| Macro | 21 | 48 | 0.333656 | 0.738889 | 0.594778 |

These scores describe the exported rows only, NOT verified aligned model performance. They cannot be included in the model ranking.

## P0: export off-by-one

The synchronous runner writes review sentence_index=orig_idx (0-based, see src/runners/run_prompting_stratified.py around line 1843); the gold preparation uses the 1-based Excel sentence ID (scripts/data/prepare_excel_prompting_inputs.py, derive_gold_rows). The historical exporter (scripts/export/export_excel_with_predictions.py, build_lookup) joins review index directly to gold index and only tries text if no index match exists; it also silently defaults missing predictions to NOBORDER. For a contiguous 1-based workbook this can attach the next sentence's prediction to the current sentence and lose index 0. The stored reasons on the first rows refer to the following sentence, consistent with this mechanism. Do not repair by changing a spreadsheet label in place.

Diagnostic hypothesis: move the exported prediction on row i to row i+1, discard final export row's label, and assume original sentence 0 predicted BORDER (not independently observed). The resulting counts and scores almost exactly recover the May headline report:

| Hypothetical reconstruction | Gold | Pred | Exact F1 | Legacy F1 t=3 | One-to-one F1 t=3 |
|---|---:|---:|---:|---:|---:|
| Gaensemagd | 7 | 15 | 0.454545 | 0.823529 | 0.636364 |
| Kleist | 14 | 34 | 0.541667 | 0.700000 | 0.583333 |
| Macro | 21 | 49 | 0.498106 | 0.761765 | 0.609848 |

This is a diagnostic reconstruction, not recovered raw evidence or independent validation of the original report. With both initial boundaries excluded the reconstructed macro F1 exact = 0.460870, legacy t=3 = 0.717105, one-to-one t=3 = 0.582609. See [boundary_rescore_diagnostic.csv](boundary_rescore_diagnostic.csv). Historical exports/scorers remain unchanged; use the new strict direct loader instead. A separate exporter fix and regeneration from original review JSONL are required.

## A ranking result that survives without raw predictions

For the July controlled B/L comparison, for any tolerance, exact F1 <= one-to-one relaxed F1 <= 2 min(G,P)/(G+P), on each document. Using reported counts:
- B: Gaensemagd G=7 P=29, Kleist G=14 P=57, macro one-to-one upper bound = (14/36 + 28/71)/2 = 0.3916.
- L: exact macro F1 = 0.5844, so one-to-one relaxed F1 cannot be lower than ~0.5844.
- The reported ordering L > B is guaranteed under this metric if the exact F1/counts are correct and the same initial-boundary convention is used. This does not establish the rank of L against all other prompt variants.
- Full prompt/model rankings and precise corrected tolerant scores require raw JSONL per run. Do not compare the reconstructed May scores against July as a controlled comparison.

## Next steps

Recover the original May and July review/predictions JSONL, corresponding gold CSVs, config/summary files, Der Gevatter, and dProse corpus_stats.csv from the local project. No complete B/K-Q prediction files, STSS cache or corpus_stats.csv identified in scoped Drive searches; dProse per-text exports found but not audited here. Verify raw run identity and rescore; regenerate Excel via explicit index-base and strict text/coverage checks. Publish only verified aggregate metrics and no collaborative annotations without permission. The existing experiment registry should retain historical scores and append verified one-to-one rows after raw data recovery. 
