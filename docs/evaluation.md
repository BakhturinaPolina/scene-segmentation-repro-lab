# Evaluation

Use the strict [one-to-one evaluator](../src/eval/boundary_matching.py) for exact and tolerant scoring of complete documents. Each gold boundary and each predicted boundary can be matched at most once. The evaluator checks sentence-index alignment and text identity before scoring.

## Conventions

- Report whether the document-initial boundary is included.
- Report tolerance, usually 0 for exact placement and 1 or 3 for nearby placement.
- Distinguish macro averages over texts from micro pooling of counts.
- Count parse failures separately from genuine `NOBORDER` predictions.

## Historical and Current Scores

Historical model-selection and prompt-sweep reports used an earlier relaxed scorer. That scorer can give credit when any prediction falls near a gold boundary, even if several nearby predictions cluster around the same transition. At tolerance 0, exact matching is recovered for unique, aligned positions.

The one-to-one matcher was developed after those historical comparisons. It is the appropriate tool for new scoring. Historical rankings remain labelled as historical unless a run has been independently rescored and the result is reported as a diagnostic reconstruction.

The Excel exporter now rejects mismatched text and indices. Historical workbooks should be regenerated from authorised local inputs rather than edited in place.

See the [boundary-matching audit](reproducibility/BOUNDARY_MATCHING_AUDIT.md), [diagnostic rescoring](reproducibility/DIAGNOSTIC_RESCORING.md) and [tests](../tests/test_boundary_matching.py).
