# Corpus and Evaluation Scope

## Annotated Evaluation Corpus

The close-reading evaluation set contains three German narratives, 348 sentences and 26 annotated scene starts. The first sentence of each text is labelled as a scene start.

| Text | Sentences | Annotated starts |
|---|---:|---:|
| Das Erdbeben in Chili | 245 | 14 |
| Die Gänsemagd | 71 | 7 |
| Der Gevatter | 32 | 5 |
| Total | 348 | 26 |

These counts were checked against the local gold CSV files. The July prompt-optimisation experiment used the first two texts only: 316 sentences and 21 annotated starts.

Kleist’s annotations were reused from the GermAn Prose context described in the project report. The two Grimm tales follow the same guidelines. Detailed annotation provenance remains incompletely specified in the surviving draft notes and should not be treated as a completed inter-annotator study.

## Application Corpus

dProse contributes 327 unlabelled texts and 120,369 sentences. The tracked [full-corpus manifest](../data/manifests/dprose_full.json) independently confirms those input counts. The collection has no gold scene labels, so later boundary-rate analyses describe model behaviour rather than accuracy.

See [model selection](model-selection.md), [large-scale inference](large-scale-inference.md) and the [production summary](../outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md).
