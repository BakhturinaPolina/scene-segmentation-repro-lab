# Automatic Scene Segmentation of Literary Narratives

When does a new scene begin? This project investigates how large language models identify scene transitions in literary narratives, distinguishing a change of scene from a smaller event inside a continuous scene. The pipeline classifies candidate scene starts at sentence level, scores those predictions against human annotations, and then applies the selected production configuration to a large unlabelled German prose collection.

The principal challenge is over-segmentation: a model can treat ordinary dialogue turns, compressed plot beats or consecutive actions as new scenes. The study therefore combines model comparison, a custom boundary evaluator, large-scale batch inference, qualitative inspection and a controlled prompt-optimisation experiment.

**[Explore the Interactive Research Report](https://bakhturinapolina.github.io/scene-segmentation-repro-lab/)**

## Data

Two dataset scopes are used. The smaller annotated set supports evaluation and model comparison. The larger application corpus is unlabelled, so it measures prediction behaviour rather than accuracy.

| Dataset | Scale | Purpose |
|---|---|---|
| Annotated German narratives | 3 texts, 348 sentences, 26 annotated scene starts | Evaluation and model comparison |
| dProse corpus | 327 texts, 120,369 sentences | Large-scale application and analysis of model behaviour |

The first sentence of each annotated text is counted as a scene start. Complete annotation provenance and individual text descriptions are in the [interactive report](https://bakhturinapolina.github.io/scene-segmentation-repro-lab/) and [corpus notes](docs/corpus.md).

## Methodology

### LLM-Based Scene Boundary Detection

The pipeline processes each narrative sentence by sentence, builds a surrounding context window and asks the model for a structured boundary label. Prompt families operationalise different definitions of narrative discontinuity. Family B, used for model selection and the full-corpus run, treats a new scene as a significant change in time, place, characters or ongoing action. Later prompt variants, including Strict L, require a major break and instruct the model to prefer continuity when in doubt.

### Boundary Evaluation and Model Selection

Model configurations are compared with exact matching and with tolerant matching that accepts nearby sentence placements. Historical relaxed scores used an earlier convention that could ignore extra predictions close to an annotated boundary. The custom Python [one-to-one matcher](src/eval/boundary_matching.py) pairs each annotated start with at most one prediction, so several nearby guesses cannot all receive credit for the same transition. Implementation details and the alignment audit are in the [evaluation notes](docs/evaluation.md) and [boundary-matching audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md).

### Large-Scale Inference

The selected production configuration, Gemini 2.5 Pro with Family B, was applied to the 327 unlabelled dProse texts through the Gemini Batch API. The batch pipeline records request status, retries failed predictions and finally remediates remaining unparsed sentences. Coverage after remediation is not an accuracy measurement.

### Error Analysis and Prompt Optimisation

Predicted boundary rates, short inferred scenes and consecutive scene starts motivated manual inspection of narrative passages. That inspection, together with the annotated error counts, led to a controlled comparison of alternative prompt definitions on two annotated texts and a follow-up comparison on four unlabelled dProse texts.

## Main Findings

### Evaluation and Model Selection

On the three annotated narratives, Gemini 2.5 Pro with reasoning enabled achieved the best historical relaxed macro F1 of 0.81, while Claude Opus 4 achieved the best exact macro F1 of 0.51. The preferred model therefore depends on whether approximate or exact boundary placement is prioritised. These historical relaxed scores use the earlier evaluation convention, not the subsequently developed one-to-one matcher. The five-configuration comparison is in the [interactive report](https://bakhturinapolina.github.io/scene-segmentation-repro-lab/) and [model-selection notes](docs/model-selection.md).

### Large-Scale Corpus Application

Across 327 unlabelled narratives, the median per-text predicted boundary rate was 24%, and the average per-text share of inferred scenes spanning one or two sentences was 54%. These patterns motivated further investigation of potential over-segmentation. They are predicted segmentation patterns, not verified error rates. dProse has no gold scene labels.

### Qualitative Analysis

Manual inspection identified narrative structures that challenge the distinction between scene transitions and smaller events, including sustained dialogue, compressed narration and sequences of consecutive actions. The complete cause taxonomy and passage-level evidence are in the [interactive report](https://bakhturinapolina.github.io/scene-segmentation-repro-lab/) and [qualitative notes](docs/corpora/DPROSE_BORDER_RATE_CAUSE_TYPES.md).

### Prompt Optimisation

A stricter operational definition of scene boundaries considerably reduced extra predictions while maintaining high recall.

| Metric | Baseline B | Strict L |
|---|---:|---:|
| Exact macro F1 | 0.378 | 0.584 |
| False positives | 66 | 25 |
| Macro recall | 0.964 | 0.929 |

This controlled experiment used two annotated narratives. Precision, recall and F1 are macro-averaged over those texts; the false-positive counts are aggregated. A follow-up comparison on four unlabelled dProse texts found that Strict L produced approximately 35% fewer predicted scene starts. That unlabelled comparison demonstrates a change in prediction behaviour, not a verified accuracy improvement. Strict L was not used for the complete 327-text production run.

## Reproducibility

The public repository includes the prompt definitions, the offline boundary evaluator, the batch-processing implementation, evaluation tests and supporting experiment documentation. The evaluator tests run without a GPU, API key or corpus files:

```bash
python -m unittest discover -s tests -p 'test_boundary_matching.py'
```

The complete corpora, restricted annotations and historical raw model outputs are not included. The repository therefore supports inspection of methods and selected evidence, but not independent reconstruction of every historical run from public files alone. Setup details are in [environment notes](docs/setup/ENVIRONMENT_SETUP.md).

## Repository Navigation

| Location | Purpose |
|---|---|
| [src/](src/) | Pipeline, prompts, runners and evaluators |
| [src/prompts/](src/prompts/) | Prompt families, including Baseline B and Strict L |
| [src/eval/boundary_matching.py](src/eval/boundary_matching.py) and [tests/](tests/) | One-to-one evaluation and regression tests |
| [docs/](docs/) | Corpus, evaluation, inference and reproducibility documentation |
| [outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md](outputs/runs/dprose_batch/dprose-full-corpus/final_outputs/final_report.md) | Production corpus summary |
| [Interactive research report](https://bakhturinapolina.github.io/scene-segmentation-repro-lab/) | Full narrative, figures and qualitative analysis |

## Research Context

The work extends the scene-segmentation task and upstream implementation of [Zehe, Fischer and Hotho (NAACL 2025)](https://aclanthology.org/2025.naacl-long.500/). Scores from that paper are not directly comparable with the annotated German narratives used here, because the corpora, sampling and evaluation settings differ. See [LICENSE](LICENSE) for the original software license. Third-party texts, annotations and the source paper remain under their own terms.
