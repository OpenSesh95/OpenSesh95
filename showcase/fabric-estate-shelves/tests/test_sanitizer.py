import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fabric_estate_shelves.sanitizer import scan_text

# Sensitive-looking strings are assembled at runtime so this file itself
# stays clean under the scanner it tests.
ADDR = ".".join(["192", "168", "1", "10"])
MAIL = "person" + "@" + "real-domain" + ".net"
SECRET = "api" + "_key" + ' = "' + "x" * 16 + '"'

class SanitizerTests(unittest.TestCase):
    def test_flags_address_email_and_secret(self):
        kinds = {f.kind for f in scan_text(f"{ADDR}\n{MAIL}\n{SECRET}\n")}
        self.assertEqual(kinds, {"ipv4-address", "email-address", "secret-assignment"})

    def test_synthetic_examples_are_clean(self):
        text = "node-alpha at alpha.example.invalid; owner team@example.invalid\n"
        self.assertEqual(scan_text(text), [])

    def test_line_numbers_reported(self):
        findings = scan_text(f"clean\n{ADDR}\n")
        self.assertEqual([(f.line, f.kind) for f in findings], [(2, "ipv4-address")])

if __name__ == "__main__":
    unittest.main()
