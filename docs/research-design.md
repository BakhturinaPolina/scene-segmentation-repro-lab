# Research Design

The project develops and evaluates sentence-level scene-boundary classification in literary prose.

## Workflow

1. Prepare sentence-aligned annotated texts and treat the first sentence as the start of scene 1.
2. Compare prompt families and model configurations on annotated material.
3. Score exact matches and tolerant matches, distinguishing the historical relaxed convention from the later one-to-one matcher.
4. Apply the selected production configuration to unlabelled dProse, monitoring parse failures, cost and predicted boundary rates.
5. Inspect over-segmentation and other failure modes. Production boundary rates are not accuracy estimates.
6. Compare stricter prompt definitions on the annotated development texts and on a small unlabelled transfer set.

## Evidence

- [Experiment registry](reproducibility/experiment_registry.csv)
- [Evaluation and alignment audit](reproducibility/BOUNDARY_MATCHING_AUDIT.md)
- [Diagnostic rescoring](reproducibility/DIAGNOSTIC_RESCORING.md)
- [Model selection](model-selection.md)
- [Corpus spot checks](corpora/DPROSE_CORPUS_SPOT_CHECKS.md)
- [Production summary](../outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md)
- [Environment](setup/ENVIRONMENT_SETUP.md)

Historical rankings used the earlier relaxed scoring convention. Diagnostic one-to-one rescoring is reported separately and does not replace those historical figures.
