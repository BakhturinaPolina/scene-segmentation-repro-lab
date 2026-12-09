# Portfolio experiment audit — scene segmentation

Date: 2026-12-09
Scope: first-pass audit of tracked evidence on main at daf30718fc8e5007ff21779f68b4cc84f53b96d4. This is a working document for the December 15 portfolio report, not a peer-reviewed performance claim. No new model calls, no replacement of historical scores, and no publication of raw texts or predictions.

## Decision and evidence status

Use this repository as the portfolio entry point; the earlier Scene_Segmentation_Research repo is a setup-stage archive. Use the existing July report draft and final dProse report as source material, with corrections and limitations below. The adjacent [experiment_registry.csv](experiment_registry.csv) contains 37 selected run/configuration or evaluation records. It is not a complete run ledger. Rows are separated by evaluation protocol; empty cells mean not established from inspected evidence, not zero. Historical scores at nonzero tolerance are explicitly labelled legacy. Values from reports retain their reported precision.

Verification labels:
- report_only: transcribed from a tracked report, raw results not independently recomputed.
- cross_report: corroborated by more than one tracked report, not independently recomputed.
- aggregate_arithmetic_checked: simple counts/derived exact F1 checked against reported per-document evidence, not raw predictions.
- manifest_count_verified: independently counted manifest entries and summed declared sentence counts; production completion remains report-based.
- partial_not_benchmark / diagnostic_only: intentionally excluded from headline rankings.

## 1. Corpus identity and scope

| Corpus/text | Sentences | Gold boundaries | Evidence |
|---|---:|---:|---|
| Die Gänsemagd | 71 | 7 | excel_batch manifest + later report draft + July sweep |
| Das Erdbeben in Chili (Kleist) | 245 | 14 | same |
| Der Gevatter | 32 | 5 | July artifact + later report draft |
| Close-reading set total | 348 | 26 | sum; 7.47% gold boundary prevalence |
| dProse subsample | 120,369 | not available | full manifest + final report |

The earlier Report_Automatic Scene Segmentation.md reverses Kleist and Gaensemagd counts. The later draft and manifest agree on the correct mapping. Original gold CSVs/XLSX are not tracked; independently verify labels and first-sentence treatment before publication. The later draft notes unresolved Grimm edition/annotation provenance, annotators/adjudication/IAA, and dProse sampling rationale. First sentence is included as a boundary in the close-reading gold convention; production forces index 0 to start scene 1. Report this explicitly; evaluate sensitivity excluding document-initial boundaries.

Independently parsed data/manifests/dprose_full.json: 327 entries, 327 unique slugs, sum 120369 matches declared total; mean 368.1009, median 359, min 76, max 762 sentences. These are manifest input counts, not independent evidence of successful predictions.

## 2. Comparability groups

| Group | Scope | Interpretation |
|---|---|---|
| STSS pilot A–J | 60 stratified sentences, two novels | prompt screening, selection bias |
| STSS Phase C | 892 stratified sampled positions | micro F1 0.7730 exact / 0.8301 legacy ±3; not full novels |
| STSS natural prevalence | partial cache, 819/5025 of one novel | not a completed benchmark |
| May model selection | 316 sentences, 21 borders, two gold texts; OpenRouter; 409-token context; macro | compare configurations within series, not with stratified STSS |
| July Gemini Batch B/K–Q | same two gold texts; 12 sentences each side; fixed gemini-2.5-pro, temp 0, thinking_budget=-1, max output 2048 | strongest within-series controlled prompt comparison |
| July Gevatter | 32 sentences, 5 borders | small extra document; three-text macro is not a held-out test of prompt L |
| dProse production and spot check | 327 texts and four-text B/L rerun, no gold | coverage, output distribution, cost and plausibility only |
| SSC/QLoRA | separate model training/diagnostic protocols | no comparable successful supervised benchmark established |

The May prompt report incorrectly says that 892 stratified positions constitute all sentences in both novels. Later run notes show 5025 + 5906 = 10931 sentences across the two novels; 892 is a stratified subset. Keep micro vs unweighted document macro explicit. Do not claim superiority to Zehe et al. (2025): Test-Full, training data, sampling, metric implementation and model families differ.

May Gemini reasoning-on 0.4981 / 0.7617 vs July Batch B 0.3776 / 0.5373 is not a one-factor context experiment: API, thinking controls and context all differ. Treat context as a hypothesis, not a demonstrated cause. In July, K–Q are refinements of B; do not merge rankings with A–J or call all 17 variants a single benchmark.

## 3. P0: relaxed F1 audit

Inspected src/eval/excel_gold_scoring.py::score_with_tolerance and src/runners/run_prompting_stratified.py::evaluate_sampled. Both count TP as gold boundaries with any predicted boundary in the tolerance window, FP as predicted boundaries with no gold nearby, and FN as unmatched gold. This is not a one-to-one assignment. Multiple nearby predictions can be ignored in FP counts; one prediction may also recall multiple nearby gold borders. At tolerance 0, ordinary exact matching is recovered for unique, valid indices and aligned full inputs.

Synthetic counterexample (0-based positions, document length 12): gold = [5], predictions = [4,5,6], tolerance=1. Legacy TP=1 FP=0 FN=0 => F1=1. One-to-one maximum-cardinality matching gives TP=1 FP=2 FN=0 => precision 1/3, recall 1, F1=0.5. Second example gold=[4,6], pred=[5], tolerance=1: legacy F1=1; one-to-one F1=2/3. These are analytical checks of code logic, not re-scoring real predictions.

The tracked paper text describes moving predictions to nearby gold positions and then computing F1, followed by macro over texts. Whether the exact upstream implementation is equivalent to our legacy scorer requires verification; upstream is git-ignored here. Do not label our legacy tolerance metric strictly paper-identical.

Next: implement a separate one-to-one relaxed scorer (maximum-cardinality sorted matching within tolerance, optionally minimum total distance as a tie-break), retain legacy metrics, verify tolerance 0 equality, and add tests for duplicate predictions, multiple nearby golds, missing/duplicate indices, document boundaries, invalid labels and first-sentence inclusion. Report both F1 and predicted/gold counts for full evaluation. For sampled evaluation, define eligible gold positions and avoid matching across documents; do not treat unsampled positions as observed negatives. Re-score existing predictions offline once available. The loaders currently normalize unknown labels to NOBORDER, overwrite duplicate positions, and do not enforce complete coverage; add fail-fast checks and report invalid/missing labels before scoring. No scoring code is modified in this audit.

## 4. P1: headline findings with bounded claims

- Controlled July batch B vs L: 86 -> 44 predicted borders (48.84% reduction), 21 gold; 4.095x -> 2.095x gold. Macro exact F1 0.3776 -> 0.5844 (+0.2068); macro exact recall 0.9643 -> 0.9285 (-0.0358). Legacy relaxed ±3 F1 0.5373 -> 0.7832 (+0.2459), subject to P0. Reported per-document counts give B: 7/7 and 13/14 exact matches (20/21 micro recall); L: 7/7 and 12/14 (19/21). From those counts, macro exact F1 B = (14/36 + 26/71)/2 = 0.3775, L = (14/24 + 24/41)/2 = 0.58435 (rounding accounts for ~0.0001). Raw positions not checked. L is promising within this small development set, not independently validated.
- Gevatter B: 6 predictions, 5 gold, F1 exact 0.3636 implies 2 exact matches (2*2/11). Legacy relaxed 0.9091 does not establish one-to-one recovery. The three-text draft reports Gemini reasoning-on macro ~0.45 exact / 0.81 legacy relaxed; approximate recalculation from the two-text macro and Gevatter gives (2*0.4981+0.3636)/3=0.4533 and (2*0.7617+0.9091)/3=0.8108. For the other models use rounded reported scores until original summaries are recovered. Opus leads exact three-text F1 (~0.51); Gemini on leads legacy relaxed (~0.81). Do not imply one universal winner.
- dProse: final report states ~USD514, median per-book border rate 24%, corpus median of per-book median scene lengths 2 sentences, mean per-book short-scene share 54%, 16 border-rate outliers, 67,504 sentences flagged for manual review (56.08% of 120,369). 40 unresolved sentences (0.0332%) were patched by neighbour agreement; 100% final coverage is not 100% model parse success or accuracy. The report calls mean parse success after remediation 100%; separate raw API validity, retries, patches and final completion. Earlier root pilot artifacts are stale. Need per-book stats to verify distributions.
- Four unlabelled spot texts: B=234, L=153 predicted borders, reduction 34.62%. No inference about accuracy/precision without gold.
- Fine-tuning E0_anchor (HF Jobs, Llama-3.2-3B, 2 epochs, fold A, 5906 held-out sentences): reported zero BORDER predictions and zero parse failures; F1=0. This is a completed diagnostic with failed pass criterion. E3 JSON run status is partial in its own log, later anchor note reports collapse; verify immutable artifacts before treating as complete. SSC one-epoch F1 ~0.0089 is a smoke baseline with train/test overlap per earlier gap review. Keep both out of successful method rankings. Fine-tune 'family L' (CoT-list) is a different naming namespace from July strict prompting L.

## 5. P1: pipeline contract and evidence access

Family B template requests label+confidence; enforced production JSON schema requests label+reason. Document actual API response contract, not confidence-based calibration unless separately measured. Inspect exact run config when comparing models. Distinguish parse failure from genuine NOBORDER.

.gitignore excludes bulk data, upstream, most run predictions and outputs/analysis. The tracked report text, source code and manifests are available but the original Excel gold, May/July prediction caches, aggregate score tables and production per-book metrics are generally not tracked. Retrieve from local machine or authorized storage; check hashes where provided. Never publish licensed or collaborative raw text/annotations without permission. Prefer sanitized boundary-position pairs and small summary tables with provenance; no raw reasons required for metrics. Audit and CSV live under docs/reproducibility rather than ignored outputs/analysis.

## 6. Next steps and release gates

1. Recover gold CSVs + prediction files for May model sweep, July B/K–Q, Gevatter, STSS stratified, and dProse corpus_stats.csv. Confirm run IDs, source hashes and index base (Excel 1-based vs sync runner 0-based; dProse 0-based).
2. Implement/test supplemental one-to-one scorer, rescore all available gold runs with no API calls, include exact and legacy F1, macro and micro, and boundary ratios. Keep separate series; quantify ranking changes.
3. Validate full coverage, missing/invalid labels and patch accounting; verify dProse distribution summaries against corpus_stats.csv; confirm annotation provenance and permission to show illustrative text.
4. Extend registry with per-document records, run-specific parameters, post-processing experiments, exact sources and verification status. Keep unverified/partial/diagnostic rows out of headline comparison charts.
5. Produce HTML and revise README only after numeric evidence gates or explicitly label report-based numbers as preliminary. The exact July B/L comparison and manifest input volume can already support a first draft. No need to rerun 120k inference or new paid experiments for the portfolio.

## Tracked source index

- [docs/prompting/EXCEL_EXPERIMENTS_COMPARISON_REPORT.md](../../docs/prompting/EXCEL_EXPERIMENTS_COMPARISON_REPORT.md)
- [docs/prompting/EXCEL_PROMPTING_2026-05-30_REPORT.md](../../docs/prompting/EXCEL_PROMPTING_2026-05-30_REPORT.md)
- [docs/prompting/PROMPTING_RESULTS_REPORT.md](../../docs/prompting/PROMPTING_RESULTS_REPORT.md)
- [docs/prompting/EXCEL_GEMINI_BATCH_FAMILIES_REPORT.md](../../docs/prompting/EXCEL_GEMINI_BATCH_FAMILIES_REPORT.md)
- [docs/corpora/report_automatic_scene_segmentation/Report_Automatic Scene Segmentation_draft.md](../../docs/corpora/report_automatic_scene_segmentation/Report_Automatic%20Scene%20Segmentation_draft.md)
- [research_log/artifacts/artifact__gevatter-gemini-reasoning-on__summary.md](../../research_log/artifacts/artifact__gevatter-gemini-reasoning-on__summary.md)
- [research_log/runs/2026-06-06__prompting__baseline__nemotron-full-eval-stss2.md](../../research_log/runs/2026-06-06__prompting__baseline__nemotron-full-eval-stss2.md)
- [research_log/runs/2026-06-14__llama__experiment__stss2-e0-anchor-fold-a.md](../../research_log/runs/2026-06-14__llama__experiment__stss2-e0-anchor-fold-a.md)
- [outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md](../../outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md)
- [research_log/artifacts/artifact__dprose-familyL-spot-rerun__B-vs-L-comparison.md](../../research_log/artifacts/artifact__dprose-familyL-spot-rerun__B-vs-L-comparison.md)
- [Excel batch manifest](../../data/manifests/excel_batch.json)
- [dProse full manifest](../../data/manifests/dprose_full.json)
- [Excel scoring implementation](../../src/eval/excel_gold_scoring.py)
- [Stratified runner](../../src/runners/run_prompting_stratified.py)
- [Original paper text](../reference/2025.naacl-long.500.md)
- [Prompt B](../../src/prompts/B_zero_shot_json.txt)
- [Production JSON schema](../../src/prompts/json_schema_label_reason.json)
- [Historical reproducibility gap review](REPRODUCIBILITY_GAP_REVIEW.md)
