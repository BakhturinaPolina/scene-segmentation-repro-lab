# Model Selection

Five Family B configurations were compared on the annotated German narratives. The May comparison used two texts; *Der Gevatter* was added later. The table reports the historical three-text macro F1 values used in the reviewed research report.

| Configuration | Exact macro F1 | Legacy relaxed macro F1, ±3 |
|---|---:|---:|
| Gemini 2.5 Pro, reasoning on | 0.45 | 0.81 |
| Gemini 2.5 Pro, reasoning low | 0.48 | 0.75 |
| Claude Opus 4, reasoning off | 0.51 | 0.71 |
| GPT-4.1, reasoning off | 0.43 | 0.71 |
| Claude Sonnet 4, reasoning off | 0.42 | 0.63 |

Gemini 2.5 Pro with reasoning enabled leads the historical relaxed ranking. Claude Opus 4 leads exact placement. The preferred configuration therefore depends on the matching criterion. Four configurations reach 0.91 legacy relaxed F1 on *Der Gevatter*, so that short text alone does not decide the ranking.

These relaxed scores use the earlier evaluation convention, not the one-to-one matcher. Saved review files later allowed an offline diagnostic rescoring of the same runs. That reconstruction recovered the historical rounded ranking and is recorded separately in [diagnostic rescoring](reproducibility/DIAGNOSTIC_RESCORING.md). The historical table above remains the reported model-selection result.

Production inference used Gemini 2.5 Pro with Family B because the original study treated relaxed placement as the headline metric. That choice is a historical research decision, not a claim that one model is uniformly superior.

Two-text May scores are in [EXCEL_EXPERIMENTS_COMPARISON_REPORT.md](prompting/EXCEL_EXPERIMENTS_COMPARISON_REPORT.md). Per-text production-model scores appear in the interactive report.
