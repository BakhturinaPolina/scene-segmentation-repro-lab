# Prompt Optimisation

The July 2026 Gemini Batch experiment compared Baseline B with precision-oriented variants K–Q on two annotated texts: *Die Gänsemagd* and *Das Erdbeben in Chili*. The run used `gemini-2.5-pro`, 12 sentences of context on each side, temperature 0 and the production JSON schema. Only the prompt family varied.

| Prompt | Exact macro F1 |
|---|---:|
| L — Major discontinuity | 0.584 |
| Q — Combined rules | 0.484 |
| N — Rarity cue | 0.437 |
| B — Production baseline | 0.378 |
| M — False-positive guard | 0.371 |
| K — Negative examples | 0.370 |
| O — Fairy-tale examples | 0.346 |
| P — Counterexample | 0.343 |

Strict L raised exact macro F1 from 0.378 to 0.584. Macro precision rose from 0.235 to 0.428 and macro recall fell from 0.964 to 0.929. Aggregated false positives fell from 66 to 25; false negatives rose from 1 to 2.

These exact scores use tolerance 0, where historical and one-to-one matching agree for aligned unique positions. Offline rescoring of the saved B and L predictions recovered the same rounded values. See [EXCEL_GEMINI_BATCH_FAMILIES_REPORT.md](EXCEL_GEMINI_BATCH_FAMILIES_REPORT.md) and [diagnostic rescoring](../reproducibility/DIAGNOSTIC_RESCORING.md).

## Unlabelled Transfer Check

Four contrasting dProse texts, 941 sentences, were rerun with Strict L and compared with the production Family B labels. Predicted starts fell from 234 to 153, approximately 35% fewer. Two Strict L responses could not be parsed. This comparison measures a change in prediction behaviour. It does not measure accuracy, and Strict L was not applied to the full 327-text production run.
