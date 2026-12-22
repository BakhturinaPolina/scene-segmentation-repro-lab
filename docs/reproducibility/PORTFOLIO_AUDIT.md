# Public Release Audit

Date: 2026-12-22

This note records the public-tree changes made for external research review. Git history is not rewritten. Unique excluded materials remain in the local research workspace.

## Publication Scope

The public repository now emphasises the current scientific project: prompts, evaluation code, batch inference, tests, selected experimental summaries and the interactive report. Internal research logs, planning notes, smoke-test reproduction metadata, review dumps and draft conference reports were removed from public tracking.

## Materials Removed from Public Tracking

- `research_log/` including templates, sync notes, smoke-test runs and internal execution records
- `docs/planning/`
- `docs/phases/`
- `outputs/reproduction/`
- `review/`
- `notebooks/`
- `docs/index.html` (older report)
- `docs/corpora/DPROSE_CORPUS_SPOT_CHECKS_EDIT.md`
- `docs/corpora/report_automatic_scene_segmentation/` draft reports, figures and conference notes

Cited scientific conclusions from those materials were retained in the documentation index, model-selection notes, prompt-optimisation notes and diagnostic rescoring record.

## Remaining Qualifications

Historical relaxed scores remain labelled as historical. Diagnostic one-to-one rescoring is reported separately. The unlabelled dProse run measures production behaviour, not accuracy. Full corpora, restricted annotations and raw model outputs remain outside the public repository.

The public-tree scanner checks tracked text for credential patterns, email addresses and local paths. It does not certify copyright clearance or scan Git history.

## Pages

The interactive report is published from `site/` as a static page. Jekyll is not used.
