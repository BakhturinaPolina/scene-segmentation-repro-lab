# Evaluation

Use the strict [one-to-one evaluator](../src/eval/boundary_matching.py) for exact and tolerant scoring. Each gold and predicted boundary can be matched once within a document. Report initial-boundary convention, tolerance, macro/micro aggregation and parse failures. Historical export diagnostics are not verified model rankings. See [audit](reproducibility/BOUNDARY_MATCHING_AUDIT.md).

The Excel exporter now rejects mismatched text and indices; regenerate historical workbooks from authorized local inputs.
