import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from importlib.resources import files
from imed_toolkit import validate_svg, validate_questions, interleave

class QA(unittest.TestCase):
    def test_schema_parity(self):
        self.assertEqual(json.loads(files("imed_toolkit").joinpath("assessment-v1.schema.json").read_text()), json.loads(Path("schemas/assessment-v1.schema.json").read_text()))
    def test_processing_instruction(self):
        self.assertTrue(validate_svg('<?xml-stylesheet href="external.css"?><svg xmlns="http://www.w3.org/2000/svg"/>'))
    def test_legacy(self):
        result = subprocess.run([sys.executable, "toolkit.py", "questions", "examples/questions.json"], capture_output=True)
        self.assertEqual(result.returncode, 0)
    def test_cli_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            for value, code in [("{",2),("[]",1),("null",1)]:
                path.write_text(value)
                result = subprocess.run([sys.executable,"toolkit.py","questions",str(path)],capture_output=True)
                self.assertEqual(result.returncode,code)
    def test_order_exhaustive(self):
        from itertools import product
        for counts in product(range(4),repeat=5):
            items=[{"tier":t,"id":(t,i)} for t,n in enumerate(counts) for i in range(n)]
            result=interleave(items,42)
            self.assertCountEqual([x["id"] for x in result],[x["id"] for x in items])
            self.assertEqual(sum(a["tier"]==b["tier"] for a,b in zip(result,result[1:])),max(0,2*max(counts)-sum(counts)-1))
