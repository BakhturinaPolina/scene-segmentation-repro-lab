# Documentation index

Project documentation grouped by theme. Start with [`planning/PROJECT_PLAN.md`](planning/PROJECT_PLAN.md) for the roadmap.

```
docs/
├── planning/           # roadmap, progress, full-corpus plans
├── setup/              # environment and tooling
├── phases/             # phase execution notes (smoke tests, stabilization)
├── prompting/          # experiment reports and model comparisons
├── corpora/            # per-corpus catalogs and cost estimates
├── reproducibility/    # gap analysis and reproducibility reviews
└── reference/          # external papers (PDF)
```

## Portfolio and current evidence

- [Portfolio report (open index.html locally)](index.html)
- [Experiment registry](reproducibility/experiment_registry.csv)
- [December experiment audit](reproducibility/EXPERIMENT_AUDIT.md)
- [One-to-one evaluation and alignment audit](reproducibility/BOUNDARY_MATCHING_AUDIT.md)

## Quick links

| Topic | Document |
|-------|----------|
| Roadmap | [`planning/PROJECT_PLAN.md`](planning/PROJECT_PLAN.md) |
| Environment | [`setup/ENVIRONMENT_SETUP.md`](setup/ENVIRONMENT_SETUP.md) |
| §5.2 prompting results | [`prompting/PROMPTING_RESULTS_REPORT.md`](prompting/PROMPTING_RESULTS_REPORT.md) |
| Excel experiments | [`prompting/EXCEL_EXPERIMENTS_COMPARISON_REPORT.md`](prompting/EXCEL_EXPERIMENTS_COMPARISON_REPORT.md) |
| NAACL 2025 paper corpus | [`corpora/SCENE_SEGMENTATION_DE_BOOK_LIST.md`](corpora/SCENE_SEGMENTATION_DE_BOOK_LIST.md) |
| dProse pilot sanity check | [`corpora/DPROSE_PILOT_SANITY_CHECK.md`](corpora/DPROSE_PILOT_SANITY_CHECK.md) |
| dProse full-corpus spot-checks | [`corpora/DPROSE_CORPUS_SPOT_CHECKS.md`](corpora/DPROSE_CORPUS_SPOT_CHECKS.md) |
| dProse cost estimate | [`corpora/DPROSE_COST_ESTIMATE.md`](corpora/DPROSE_COST_ESTIMATE.md) |
| Reproducibility gaps | [`reproducibility/REPRODUCIBILITY_GAP_REVIEW.md`](reproducibility/REPRODUCIBILITY_GAP_REVIEW.md) |
| Source paper (PDF) | [`reference/2025.naacl-long.500.pdf`](reference/2025.naacl-long.500.pdf) |

Historical `research_log/` notes may still cite old flat paths from before the `data/`, `docs/`, and `outputs/` layout changes.

- [Public release and portfolio audit](reproducibility/PORTFOLIO_AUDIT.md)

## Research reading order

1. [Research design](research-design.md)
2. [Corpus](corpus.md)
3. [Evaluation](evaluation.md)
4. [Large-scale inference](large-scale-inference.md)
5. [Release audit](reproducibility/PORTFOLIO_AUDIT.md)
