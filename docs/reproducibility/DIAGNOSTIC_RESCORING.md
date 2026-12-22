# Diagnostic Offline Rescoring

Date: 2026-12-22  
Scope: offline rescoring of locally retained gold CSVs and saved prediction files. No new model calls were made. Historical reported scores are unchanged.

Raw texts, annotations and prediction files are not published. This note records aggregate diagnostic results only.

## Gold Checks

| Text | Sentences | Annotated starts | First sentence |
|---|---:|---:|---|
| Die Gänsemagd | 71 | 7 | `BORDER` |
| Das Erdbeben in Chili | 245 | 14 | `BORDER` |
| Der Gevatter | 32 | 5 | `BORDER` |

Gold indices are 1-based. Review JSONL indices for the May and Gevatter runs are 0-based and aligned after subtracting the index base.

## July Prompt Sweep, Two Annotated Texts

Exact one-to-one scoring of the saved Gemini Batch predictions recovered the reported Baseline B and Strict L counts.

| Prompt | Macro precision | Macro recall | Macro exact F1 | False positives | False negatives |
|---|---:|---:|---:|---:|---:|
| B | 0.235 | 0.964 | 0.378 | 66 | 1 |
| L | 0.428 | 0.929 | 0.584 | 25 | 2 |

K, N and P also aligned and produced exact macro F1 values consistent with the July report. M, O and Q contain unparsed rows with missing labels; they were not fully rescored with the strict loader.

## Historical Model Selection

Saved May and Gevatter review files aligned to gold and recovered the historical rounded three-text ranking.

| Configuration | Diagnostic exact macro F1 | Diagnostic legacy ±3 macro F1 | Diagnostic one-to-one ±3 macro F1 |
|---|---:|---:|---:|
| Gemini 2.5 Pro, reasoning on | 0.453 | 0.811 | 0.710 |
| Gemini 2.5 Pro, reasoning low | 0.484 | 0.746 | 0.576 |
| Claude Opus 4, reasoning off | 0.513 | 0.712 | 0.524 |
| GPT-4.1, reasoning off | 0.433 | 0.714 | 0.559 |
| Claude Sonnet 4, reasoning off | 0.419 | 0.634 | 0.428 |

The diagnostic legacy ranking matches the historical report after rounding. The one-to-one relaxed ranking is a later diagnostic result. It is not a substitute for the historical model-selection table, and it was not used to choose the production configuration.

## Remaining Limits

- The public repository does not contain the raw prediction files used here.
- Historical Excel exports remain affected by the earlier off-by-one alignment issue documented in the [boundary-matching audit](BOUNDARY_MATCHING_AUDIT.md).
- Unlabelled dProse rates cannot be converted into accuracy scores.
