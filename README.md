# Literary Scene Segmentation in German Prose

This project evaluates how well large language models can divide German literary narratives into scenes. Given a sentence and its surrounding context, the model decides whether the sentence begins a new scene. A central challenge is distinguishing a change of scene from a new action within the same scene.

The repository extends the [scene segmentation research by Zehe, Fischer and Hotho](https://github.com/LSX-UniWue/scene-segmentation) with prompt experiments, a boundary evaluator and a batch processing pipeline for longer collections of prose.

## Experimental design

**Prompt evaluation.** On annotated texts, the experiments vary the instructions and context supplied to the model. Precision measures how often a proposed boundary agrees with the annotation. Recall measures how many annotated boundaries the model finds. Reporting both makes it possible to distinguish excessive splitting from missed transitions.

**Boundary matching.** The evaluator first checks that the reference and prediction files contain the same text at each sentence index. It then scores exact matches and matches within a tolerance of one or more sentences. Each reference boundary can receive credit only once, even when several predictions fall nearby.

**Corpus processing.** The batch pipeline tracks requests, retries failed predictions and flags passages for review. The dProse collection contains 327 texts and 120,369 sentences. It has no reference scene boundaries, so performance estimates come from the smaller annotated datasets.

The [research report](docs/index.html) summarizes the experiments. Some earlier runs survive only as aggregate scores. The [evaluation audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md) identifies which comparisons can be independently rescored.

## Run the evaluator

The evaluation code uses the Python standard library. Run the tests from the repository root without a GPU, model credentials or corpus files.

```bash
python3 -m unittest discover -s tests -p 'test_boundary_matching.py'
```

To score a document, supply its identifier, reference CSV and prediction JSONL file.

```bash
python3 -m src.eval.boundary_matching \
  --pair story gold.csv predictions.jsonl \
  --out scores.json
```

Both files must include `sentence_index` and `sentence_text_full`. By default, the CSV starts at index 1 and uses `ground_truth_label`. The JSONL starts at index 0 and uses `prediction_label` and `parse_ok`. Labels are `BORDER` or `NOBORDER`. The output reports scores with and without the first sentence.

The full corpora, annotations and model outputs are excluded from the repository. Running new experiments requires separate data access and the [experiment environment](docs/setup/ENVIRONMENT_SETUP.md).

## Evidence and release status

Historical tolerant scores are not interchangeable with one-to-one F1. The [alignment audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md) documents an export indexing defect; historical rankings require aligned raw predictions for verification. The unlabelled dProse run measures production behaviour, not accuracy. See [public release audit](docs/reproducibility/PORTFOLIO_AUDIT.md) and [documentation index](docs/README.md).

For a concise overview of the research workflow, see [research design](docs/research-design.md).
