# Literary Scene Segmentation: Prompt Engineering, Evaluation & Corpus-Scale NLP

Research workspace by Polina Bakhturina, extending [LSX-UniWue/scene-segmentation](https://github.com/LSX-UniWue/scene-segmentation) (Zehe, Fischer & Hotho, NAACL 2025).

**[Research portfolio report (HTML source)](docs/index.html)** · [Experiment registry](docs/reproducibility/experiment_registry.csv) · [Evaluation audit](docs/reproducibility/BOUNDARY_MATCHING_AUDIT.md)

To read the formatted report locally, clone the repository and open `docs/index.html` in a browser. It is self-contained and requires no API calls or external JavaScript. GitHub Pages deployment is not assumed.

## Research question

Can LLMs identify meaningful scene transitions in literary narratives without treating every minor action as a new scene? This project investigates sentence-level binary boundary classification, controlled prompt design, model selection, error analysis, and scaling to a German prose corpus.

## Key results (research in progress)

| Evidence | Finding |
|---|---|
| Input manifest | 327 dProse texts, 120,369 sentences (manifest counts independently checked) |
| Prompt design | A–J screening and K–Q precision-focused variants; separate evaluation series |
| Controlled July comparison | Prompt B → L: predicted borders 86 → 44 on two gold texts (21 gold borders); document-macro exact F1 0.378 → 0.584 |
| Corpus production | Gemini Batch inference, retries, anomaly review and 40 neighbour-agreement patches reported |
| Evaluation | One-to-one boundary matcher, strict index alignment, offline tests; historical tolerance scoring and export alignment limitations documented |

The July B/L arithmetic agrees with reported per-document counts; original run predictions have not yet been independently recovered and rescored. dProse lacks gold scene labels, so production coverage is not accuracy. Small annotated development sets and stratified STSS results are not directly comparable with the original paper's benchmark. SSC and QLoRA runs are diagnostics rather than competitive supervised baselines.

## Quick start: offline, no GPU or API key

```bash
git clone https://github.com/BakhturinaPolina/scene-segmentation-repro-lab.git
cd scene-segmentation-repro-lab
python -m unittest discover -s tests -p test_boundary_matching.py -v
python -m src.eval.boundary_matching --help
```

Open `docs/index.html` in a browser. To regenerate the report with the tracked registry and manifest, run `node scripts/build_portfolio_report.mjs` (Node.js 18+). If updating evidence, pass its commit SHA as the first argument so links remain pinned to the correct source snapshot.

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

### Environment

Ubuntu 24.04 + Cursor IDE + **one** virtual environment (`.venv`) with CUDA PyTorch for finetune/eval and smoke tests.

| Environment | Purpose | Activation |
|-------------|---------|------------|
| `.venv` | Finetune, eval, smoke tests (CUDA) | `source .venv/bin/activate` |

Legacy `.venv-gpu` was removed (duplicate ~8.6 GB). Use `.venv` only.

See `docs/setup/ENVIRONMENT_SETUP.md` for full details.

### GPU / full experiment setup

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

Commands that use the upstream code must run from the **clone root**:

```bash
cd upstream/scene-segmentation
python -c "import ssc.model; print('OK')"
```

Running from the wrapper root will cause `ModuleNotFoundError: No module named 'ssc'`.


For detailed reproducibility instructions, see [environment setup](docs/setup/ENVIRONMENT_SETUP.md), [project plan](docs/planning/PROJECT_PLAN.md), and [documentation index](docs/README.md). Historical research logging conventions are in [rule.md](rule.md).
