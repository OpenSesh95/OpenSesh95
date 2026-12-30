import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fabric_estate_shelves.catalog import discover_shelves, render_index, validate_shelves

def make(root, rel):
    p = root / rel; p.mkdir(parents=True); (p / "README.md").write_text("# x\n")

class CatalogTests(unittest.TestCase):
    def test_discovers_sorted_and_ignores_non_shelves(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            make(root, "fabric/02-identity-access"); make(root, "fabric/01-networking")
            make(root, "estate/01-knowledge"); make(root, "fabric/not-numbered")
            shelves = discover_shelves(root)
            self.assertEqual([(s.layer, s.number) for s in shelves],
                             [("estate", 1), ("fabric", 1), ("fabric", 2)])
            self.assertIn("01 Networking", render_index(shelves))
            self.assertEqual(validate_shelves(shelves), [])

    def test_duplicate_number_flagged(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            make(root, "fabric/01-networking"); make(root, "fabric/01-other")
            self.assertEqual(len(validate_shelves(discover_shelves(root))), 1)

    def test_missing_root_is_empty(self):
        self.assertEqual(discover_shelves(Path("/nonexistent-shelves")), [])

if __name__ == "__main__":
    unittest.main()
