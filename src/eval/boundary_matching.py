"""Offline, one-to-one scene-boundary evaluation; historical scorers unchanged."""
from __future__ import annotations

import argparse
import csv
import json
from bisect import bisect_left
from pathlib import Path


LABELS = {"BORDER", "NOBORDER"}


def _positions(values, n):
    values = list(values)
    if any(type(x) is not int or not 0 <= x < n for x in values):
        raise ValueError("Boundary positions must be integers within the document")
    if len(set(values)) != len(values):
        raise ValueError("Duplicate boundary position")
    return sorted(values)


def _metrics(tp, fp, fn):
    return {"tp": tp, "fp": fp, "fn": fn,
            "precision": tp / (tp + fp) if tp + fp else 0.0,
            "recall": tp / (tp + fn) if tp + fn else 0.0,
            "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0}


def _near(x, positions, tolerance):
    i = bisect_left(positions, x - tolerance)
    return i < len(positions) and positions[i] <= x + tolerance


def score_boundaries(gold, predicted, n, tolerance=0, exclude_initial=False):
    """Maximum-cardinality monotone matching, with a legacy score for comparison.

    Pair the earliest remaining compatible gold/prediction. If they cannot
    match, the earlier one cannot match any later element and is discarded.
    An exchange argument shows the earliest compatible pair can always be
    part of a maximum-cardinality matching. This does not minimize distance.
    """
    if type(n) is not int or n < 1:
        raise ValueError("Document length must be a positive integer")
    if type(tolerance) is not int or tolerance < 0:
        raise ValueError("Tolerance must be a nonnegative integer")
    g, p = _positions(gold, n), _positions(predicted, n)
    if exclude_initial:
        g, p = [x for x in g if x != 0], [x for x in p if x != 0]
    i = j = matches = 0
    while i < len(g) and j < len(p):
        if g[i] < p[j] - tolerance:
            i += 1
        elif p[j] < g[i] - tolerance:
            j += 1
        else:
            matches += 1
            i += 1
            j += 1
    legacy_tp = sum(_near(x, p, tolerance) for x in g)
    legacy_fp = sum(not _near(x, g, tolerance) for x in p)
    return {"gold_borders": len(g), "predicted_borders": len(p),
            "one_to_one": _metrics(matches, len(p) - matches, len(g) - matches),
            "legacy": _metrics(legacy_tp, legacy_fp, len(g) - legacy_tp)}


def _index(value, base):
    if type(value) is int:
        return value - base
    if isinstance(value, str) and value.strip().isdigit():
        return int(value) - base
    raise ValueError(f"Invalid sentence index: {value!r}")


def _label(value):
    if value not in LABELS:
        raise ValueError(f"Invalid label: {value!r}")
    return value


def _text(value):
    return " ".join(str(value or "").split())


def load_gold(path, index_base=1):
    rows = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            pos = _index(row["sentence_index"], index_base)
            if pos in rows:
                raise ValueError(f"Duplicate gold index: {pos}")
            text = _text(row.get("sentence_text_full"))
            if not text:
                raise ValueError(f"Missing gold text: {pos}")
            rows[pos] = (_label(row["ground_truth_label"]), text)
    if not rows or set(rows) != set(range(len(rows))):
        raise ValueError("Gold positions must be contiguous and complete")
    return rows


def load_review(path):
    with Path(path).open(encoding="utf-8-sig") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def align_full(gold, review, index_base=0, allow_parse_failures=False):
    """Require full coverage, unique indices, text identity and explicit labels."""
    predicted = {}
    failures = 0
    for row in review:
        pos = _index(row["sentence_index"], index_base)
        if pos not in gold or pos in predicted:
            raise ValueError(f"Unexpected or duplicate prediction index: {pos}")
        label, text = gold[pos]
        if _text(row.get("sentence_text_full")) != text:
            raise ValueError(f"Prediction text does not match gold at position {pos}")
        if "ground_truth_label" in row and _label(row["ground_truth_label"]) != label:
            raise ValueError(f"Prediction-side gold differs at position {pos}")
        if row.get("parse_ok") is not True:
            if not allow_parse_failures:
                raise ValueError(f"Failed or unverified parse at position {pos}")
            failures += 1
        predicted[pos] = _label(row["prediction_label"])
    if set(gold) != set(predicted):
        raise ValueError(f"Missing {len(set(gold) - set(predicted))} predictions")
    return {"n": len(gold), "gold": [i for i in gold if gold[i][0] == "BORDER"],
            "predicted": [i for i in predicted if predicted[i] == "BORDER"],
            "parse_failures": failures}


def align_batch(manifest, review, data_root, allow_parse_failures=False):
    """Score a complete Gemini Batch run using its manifest and slug:index keys."""
    base = manifest["index_base"]
    if type(base) is not int or base not in (0, 1):
        raise ValueError("Manifest index_base must be 0 or 1")
    entries = manifest["files"]
    by_slug = {entry["slug"]: [] for entry in entries}
    if not entries or len(by_slug) != len(entries):
        raise ValueError("Empty manifest or duplicate document slug")
    for row in review:
        slug, sep, index = str(row.get("key", "")).rpartition(":")
        if not sep or slug not in by_slug or _index(index, base) != _index(row["sentence_index"], base):
            raise ValueError("Unknown document or inconsistent batch key")
        by_slug[slug].append(row)
    docs = {}
    for entry in entries:
        slug = entry["slug"]
        gold = load_gold(Path(data_root) / entry["gold_csv"], base)
        if len(gold) != entry["sentence_count"]:
            raise ValueError(f"Manifest sentence count differs for {slug}")
        docs[slug] = align_full(gold, by_slug[slug], base, allow_parse_failures)
    if "total_sentences" in manifest and sum(d["n"] for d in docs.values()) != manifest["total_sentences"]:
        raise ValueError("Manifest total sentence count differs")
    return docs


def evaluate_documents(documents, tolerances=(0, 1, 2, 3), exclude_initial=False):
    if not documents:
        raise ValueError("At least one document is required")
    result = {"exclude_initial": exclude_initial, "documents": {}, "macro": {}, "micro": {}}
    for name, doc in documents.items():
        result["documents"][name] = {"n": doc["n"], "parse_failures": doc.get("parse_failures", 0),
            "scores": {str(t): score_boundaries(doc["gold"], doc["predicted"], doc["n"], t, exclude_initial)
                       for t in tolerances}}
    for t in map(str, tolerances):
        result["macro"][t], result["micro"][t] = {}, {}
        for metric in ("one_to_one", "legacy"):
            scores = [d["scores"][t][metric] for d in result["documents"].values()]
            result["macro"][t][metric] = {k: sum(s[k] for s in scores) / len(scores)
                                          for k in ("precision", "recall", "f1")}
            result["micro"][t][metric] = _metrics(*(sum(s[k] for s in scores) for k in ("tp", "fp", "fn")))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--pair", nargs=3, action="append", metavar=("DOC", "GOLD_CSV", "REVIEW_JSONL"),
                      help="Repeat for each fully evaluated document")
    mode.add_argument("--batch-manifest", type=Path)
    parser.add_argument("--batch-jsonl", type=Path)
    parser.add_argument("--data-root", type=Path, default=Path("data"))
    parser.add_argument("--gold-index-base", type=int, choices=(0, 1), default=1)
    parser.add_argument("--review-index-base", type=int, choices=(0, 1), default=0)
    parser.add_argument("--allow-parse-failures", action="store_true", help="Retain explicit fallback labels and count failures")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    docs = {}
    if args.batch_manifest:
        if not args.batch_jsonl:
            parser.error("--batch-jsonl is required with --batch-manifest")
        manifest = json.loads(args.batch_manifest.read_text(encoding="utf-8"))
        docs = align_batch(manifest, load_review(args.batch_jsonl), args.data_root, args.allow_parse_failures)
    else:
        if args.batch_jsonl:
            parser.error("--batch-jsonl requires --batch-manifest")
        for name, gold_path, review_path in args.pair:
            if name in docs:
                parser.error(f"Duplicate document: {name}")
            docs[name] = align_full(load_gold(gold_path, args.gold_index_base), load_review(review_path),
                                    args.review_index_base, args.allow_parse_failures)
    result = {"including_initial": evaluate_documents(docs),
              "excluding_initial": evaluate_documents(docs, exclude_initial=True)}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
