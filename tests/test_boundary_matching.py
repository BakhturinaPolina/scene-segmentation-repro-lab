import itertools
import tempfile
import unittest
from functools import lru_cache
from pathlib import Path

from src.eval.boundary_matching import align_batch, align_full, evaluate_documents, load_gold, score_boundaries


class BoundaryMatchingTests(unittest.TestCase):
    def test_duplicates_near_gold(self):
        r = score_boundaries([5], [4, 5, 6], 12, 1)
        self.assertEqual(r['legacy']['f1'], 1.0)
        self.assertEqual(r['one_to_one']['f1'], 0.5)

    def test_one_pred_near_two_gold(self):
        r = score_boundaries([4, 6], [5], 12, 1)
        self.assertEqual(r['legacy']['f1'], 1.0)
        self.assertAlmostEqual(r['one_to_one']['f1'], 2 / 3)

    def test_exact_and_empty(self):
        r = score_boundaries([0, 4], [0, 5], 6)
        self.assertEqual(r['legacy'], r['one_to_one'])
        self.assertEqual(r['one_to_one']['f1'], 0.5)
        for g, p in (([], []), ([], [0]), ([0], [])):
            self.assertEqual(score_boundaries(g, p, 2, 3)['one_to_one']['f1'], 0.0)

    def test_initial(self):
        r = score_boundaries([0, 4], [0, 5], 6, exclude_initial=True)
        self.assertEqual(r['one_to_one']['f1'], 0.0)

    def test_invalid_inputs(self):
        for g, p, n, t in (([0, 0], [], 2, 0), ([], [2], 2, 0), ([-1], [], 2, 0),
                           ([True], [], 2, 0), ([], [], 0, 0), ([], [], 2, -1)):
            with self.assertRaises(ValueError):
                score_boundaries(g, p, n, t)

    def test_exhaustive_against_dynamic_program(self):
        sets = [list(c) for k in range(7) for c in itertools.combinations(range(6), k)]
        for g, p, t in itertools.product(sets, sets, range(4)):
            @lru_cache(None)
            def optimal(i, j):
                if i == len(g) or j == len(p):
                    return 0
                return max(optimal(i + 1, j), optimal(i, j + 1),
                           1 + optimal(i + 1, j + 1) if abs(g[i] - p[j]) <= t else 0)
            r = score_boundaries(g, p, 6, t)['one_to_one']
            self.assertEqual(r['tp'], optimal(0, 0))
            self.assertEqual(r['tp'] + r['fp'], len(p))
            self.assertEqual(r['tp'] + r['fn'], len(g))

    def test_no_cross_document_matching(self):
        docs = {'a': {'n': 3, 'gold': [2], 'predicted': []},
                'b': {'n': 3, 'gold': [], 'predicted': [0]}}
        result = evaluate_documents(docs)
        self.assertEqual(result['micro']['3']['one_to_one']['f1'], 0.0)

    def test_alignment_and_validation(self):
        gold = {0: ('BORDER', 'first'), 1: ('NOBORDER', 'second')}
        review = [{'sentence_index': 0, 'sentence_text_full': 'first', 'prediction_label': 'BORDER', 'parse_ok': True},
                  {'sentence_index': 1, 'sentence_text_full': 'second', 'prediction_label': 'NOBORDER', 'parse_ok': True}]
        self.assertEqual(align_full(gold, review)['predicted'], [0])
        shifted = [dict(r, sentence_index=r['sentence_index'] + 1) for r in review]
        self.assertEqual(align_full(gold, shifted, index_base=1)['predicted'], [0])
        for bad in (review[:1], review + review[:1], shifted,
                    [dict(review[0], sentence_text_full='second'), review[1]],
                    [dict(review[0], prediction_label='UNKNOWN'), review[1]],
                    [dict(review[0], parse_ok=False), review[1]]):
            with self.assertRaises(ValueError):
                align_full(gold, bad)
        self.assertEqual(align_full(gold, [dict(review[0], parse_ok=False), review[1]],
                                   allow_parse_failures=True)['parse_failures'], 1)

    def test_batch_alignment(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / 'gold.csv'
            path.write_text('sentence_index,ground_truth_label,sentence_text_full\n1,BORDER,first\n2,NOBORDER,second\n')
            manifest = {'index_base': 1, 'total_sentences': 2,
                        'files': [{'slug': 'a', 'gold_csv': 'gold.csv', 'sentence_count': 2}]}
            rows = [{'key': 'a:1', 'sentence_index': 1, 'sentence_text_full': 'first', 'prediction_label': 'BORDER', 'parse_ok': True},
                    {'key': 'a:2', 'sentence_index': 2, 'sentence_text_full': 'second', 'prediction_label': 'NOBORDER', 'parse_ok': True}]
            self.assertEqual(align_batch(manifest, rows, root)['a']['predicted'], [0])
            with self.assertRaises(ValueError):
                align_batch(manifest, [dict(rows[0], key='a:2'), rows[1]], root)

    def test_gold_file_indices(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / 'gold.csv'
            header = 'sentence_index,ground_truth_label,sentence_text_full\n'
            path.write_text(header + '1,BORDER,first\n2,NOBORDER,second\n')
            self.assertEqual(load_gold(path)[0], ('BORDER', 'first'))
            path.write_text(header + '1,BORDER,first\n3,NOBORDER,second\n')
            with self.assertRaises(ValueError):
                load_gold(path)


if __name__ == '__main__':
    unittest.main()
