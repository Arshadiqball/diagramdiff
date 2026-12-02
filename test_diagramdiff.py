import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import diagramdiff

class DiagramDiffTests(unittest.TestCase):
    def test_reports_added_removed_and_relabeled(self):
        result = diagramdiff.diff(
            [{"id": "a", "label": "API"}, {"id": "b", "label": "DB"}],
            [{"id": "a", "label": "Gateway"}, {"id": "c", "label": "Cache"}],
        )
        self.assertEqual(result["added"], ["c"])
        self.assertEqual(result["removed"], ["b"])
        self.assertEqual(result["relabeled"], ["a"])

    def test_identical_graphs(self):
        nodes = [{"id": "a", "label": "API"}]
        self.assertEqual(diagramdiff.diff(nodes, nodes), {"added": [], "removed": [], "relabeled": []})

    def test_duplicate_id_rejected(self):
        with self.assertRaises(ValueError):
            diagramdiff.diff([{"id": "a", "label": "API"}, {"id": "a", "label": "Other"}], [])

    def test_blank_label_rejected(self):
        with self.assertRaises(ValueError):
            diagramdiff.diff([{"id": "a", "label": " "}], [])

if __name__ == "__main__":
    unittest.main()
