import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from imed_toolkit.cli import main

class SecurityTests(unittest.TestCase):
    def test_bibliography_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            notes = Path(tmp) / "notes.md"
            notes.write_text("[1]")
            bib = Path(tmp) / "bib.json"
            with bib.open("wb") as stream:
                stream.truncate(10_000_001)
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["validate","references",str(notes),"--bibliography",str(bib)]),2)
    def test_nested_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested.json"
            path.write_text("["*10000+"]"*10000)
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["validate","questions",str(path)]),2)
