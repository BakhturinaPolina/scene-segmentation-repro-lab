# Literary Scene Segmentation in German Prose

*Polina Bakhturina · Research in progress · Based on [Zehe, Fischer and Hotho (2025)](https://github.com/LSX-UniWue/scene-segmentation)*

**When does a new action warrant a new scene?** A scene can contain several actions. The task is to decide at each sentence whether the narrative has crossed a scene boundary. I tested how prompt wording affects this decision and built an evaluator that matches each predicted boundary to at most one annotated boundary and vice versa.

[Interactive report](docs/index.html) · [Experiment registry](docs/reproducibility/experiment_registry.csv) · [Evaluation audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md)

Download the HTML file and open it in a browser. The report works offline.

## What changed with the prompt?

In a controlled comparison, Gemini 2.5 Pro processed the same two annotated texts with 12 sentences of context on each side. The texts contained **21 annotated boundaries** across 316 sentences.

| Prompt | Predicted boundaries | Precision | Recall | Exact F1 |
|---|---:|---:|---:|---:|
| B | 86 | 0.235 | 0.964 | 0.378 |
| L | 44 | 0.428 | 0.929 | 0.584 |

Prompt L proposed 42 fewer boundaries. Precision rose while recall fell slightly. Even with L, the model proposed more than twice as many boundaries as the annotators marked.

The scores average the two documents equally. The [original comparison](docs/prompting/EXCEL_GEMINI_BATCH_FAMILIES_REPORT.md) supports the arithmetic. The original predictions have yet to be recovered for independent rescoring. The small development sample limits generalization.

## What scales to a larger corpus?

The dProse input manifest covers **327 texts and 120,369 sentences**. Batch processing included retries, anomaly review and 40 reported corrections based on neighbouring predictions. The corpus lacks reference boundaries, so these counts describe coverage. Accuracy requires a separate annotated sample.

## Quick start: offline, no GPU or API key

```bash
git clone https://github.com/BakhturinaPolina/scene-segmentation-repro-lab.git
cd scene-segmentation-repro-lab
python -m unittest discover -s tests -p test_boundary_matching.py -v
python -m src.eval.boundary_matching --help
```

To regenerate the report with the tracked registry and manifest, run `node scripts/build_portfolio_report.mjs` (Node.js 18+). If updating evidence, pass its commit SHA as the first argument so links remain pinned to the correct source snapshot.

To re-evaluate saved outputs (substitute local files):

```bash
python -m src.eval.boundary_matching \
  --pair Gaensemagd path/to/gold.csv path/to/review.jsonl \
  --out outputs/analysis/model_rescore.json
```

See the [boundary matching audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md) for batch-mode invocation, coverage checks and limitations. The historical scorer is preserved; the new scorer does not silently replace published scores.

## Navigate the research

| Location | Purpose |
|---|---|
| [docs/index.html](docs/index.html) | Single-file portfolio narrative and visualizations |
| [docs/reproducibility/](docs/reproducibility/) | Audits, benchmark evidence and reproducibility |
| [docs/prompting/](docs/prompting/) | Prompt experiments and model comparisons |
| [docs/corpora/](docs/corpora/) | Corpus selection, costs and manual review |
| [src/prompts/](src/prompts/) | Prompt families A–Q and response schemas |
| [src/runners/](src/runners/) | Prompting, batch inference and baseline runners |
| [src/eval/](src/eval/) | Historical and one-to-one evaluators |
| [scripts/](scripts/) | Data preparation, evaluation and report generation |
| [research_log/](research_log/) | Structured runs, decisions, issues and artifacts |
| [data/manifests/](data/manifests/) | Tracked input manifests and checksums |
| [tests/](tests/) | Regression and evaluation tests |

## Status and data availability

The project progressed beyond smoke tests to STSS prompt screening, close-reading model selection, controlled Gemini Batch comparisons, corpus-scale processing, fine-tuning diagnostics and a December 2026 metric audit. Full recovery of original run predictions, independent held-out validation and paper-aligned benchmark reproduction remain open.

Bulk corpora, annotations, API caches and training outputs are deliberately excluded from version control. The repository retains manifests, code, selected reports and structured logs. Obtain data and credentials separately, respecting access restrictions and licensing. Do not commit keys or collaborative raw annotations.

## Full experiment environment

The GPU experiments used Ubuntu 24.04 and a Python virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
```

#### Verify GPU

```bash
source .venv/bin/activate
nvidia-smi   # must work before torch CUDA will work
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

If `nvidia-smi` reports **Driver/library version mismatch**, reboot so the loaded kernel module matches the installed driver.

### Working directory

For commands that import the upstream package, switch to the root of a separate upstream clone:

```bash
cd /path/to/scene-segmentation
python -c "import ssc.model; print('OK')"
```

Running from the wrapper root will cause `ModuleNotFoundError: No module named 'ssc'`.


For detailed reproducibility instructions, see [environment setup](docs/setup/ENVIRONMENT_SETUP.md), [project plan](docs/planning/PROJECT_PLAN.md), and [documentation index](docs/README.md). Historical research logging conventions are in [rule.md](rule.md).
