import io, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fabric_estate_shelves.cli import main

class CliTests(unittest.TestCase):
    def test_scan_clean_tree_exits_zero(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("# clean, synthetic only\n")
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(main(["scan", d]), 0)
            self.assertIn("0 finding(s)", out.getvalue())

    def test_index_lists_shelves(self):
        with tempfile.TemporaryDirectory() as d:
            shelf = Path(d) / "fabric" / "01-networking"
            shelf.mkdir(parents=True); (shelf / "README.md").write_text("# x\n")
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(main(["index", d]), 0)
            self.assertIn("Networking", out.getvalue())

if __name__ == "__main__":
    unittest.main()
