# Research design

The project develops and evaluates sentence-level scene boundary classification in literary prose.

1. Prepare sentence-aligned annotated texts.
2. Compare prompt families and model configurations on annotated material.
3. Evaluate exact and one-to-one tolerant boundary matching, with explicit initial-boundary conventions.
4. Apply the selected production configuration to unlabelled dProse, monitoring parse failures, cost and boundary rates.
5. Inspect oversegmentation and other failure modes. Production boundary rates are not accuracy estimates.

## Evidence

- [Experiment registry](reproducibility/experiment_registry.csv)
- [Evaluation and alignment audit](reproducibility/BOUNDARY_MATCHING_AUDIT.md)
- [Corpus spot checks](corpora/DPROSE_CORPUS_SPOT_CHECKS.md)
- [Production summary](../outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md)
- [Environment](setup/ENVIRONMENT_SETUP.md)

Historical rankings are provisional where aligned raw predictions are unavailable.
