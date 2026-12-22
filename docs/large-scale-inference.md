# Large-Scale Inference

The saved production report records Gemini 2.5 Pro, Family B, 12 sentences of context on each side, 327 texts and 120,369 sentences. Estimated cost is approximately US$514.

## Reported Corpus Patterns

These figures were checked against `corpus_stats.csv` on the local research machine:

- Median per-text predicted `BORDER` rate: 0.24.
- Mean per-text predicted `BORDER` rate: 0.239.
- Pooled corpus `BORDER` rate: 0.239.
- Average per-text share of one-to-two-sentence scenes: 0.540.
- Median per-text short-scene share: 0.544.

The 24% and 54% figures used in the report are therefore per-text summaries. They are close to, but not identical in definition to, pooled corpus rates.

Forty unresolved sentences received neighbour-agreement patches. Those patches concern sentences, not documents. Complete labels after remediation do not imply accuracy or 100% raw model parse success. The initial sentence of every text is forced to start a scene.

[Production summary](../outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md) · [Spot checks](corpora/DPROSE_CORPUS_SPOT_CHECKS.md) · [Error taxonomy](corpora/DPROSE_BORDER_RATE_CAUSE_TYPES.md)
