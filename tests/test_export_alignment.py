import unittest
from scripts.export.export_excel_with_predictions import build_lookup

class ExportAlignmentTests(unittest.TestCase):
    def setUp(self):
        self.gold = [
            {"sentence_index": 1, "sentence_text_full": "A", "ground_truth_label": "BORDER"},
            {"sentence_index": 2, "sentence_text_full": "B", "ground_truth_label": "NOBORDER"},
        ]
        self.pred = [
            {"sentence_index": 0, "sentence_text_full": "A", "prediction_label": "BORDER", "parse_ok": True},
            {"sentence_index": 1, "sentence_text_full": "B", "prediction_label": "NOBORDER", "parse_ok": True},
        ]

    def test_alignment(self):
        by_idx, _ = build_lookup(self.gold, self.pred)
        self.assertEqual(by_idx[1]["eval_status"], "TP")
        self.assertEqual(by_idx[2]["eval_status"], "TN")

    def test_missing(self):
        with self.assertRaises(ValueError):
            build_lookup(self.gold, self.pred[:1])

    def test_mismatch(self):
        self.pred[0]["sentence_text_full"] = "B"
        with self.assertRaises(ValueError):
            build_lookup(self.gold, self.pred)

    def test_duplicate(self):
        self.pred[1]["sentence_index"] = 0
        with self.assertRaises(ValueError):
            build_lookup(self.gold, self.pred)

    def test_parse_failure(self):
        self.pred[0]["parse_ok"] = False
        with self.assertRaises(ValueError):
            build_lookup(self.gold, self.pred)
