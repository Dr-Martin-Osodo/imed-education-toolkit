import unittest
import json
import subprocess
import sys
from pathlib import Path
from imed_toolkit import *

class Foundation(unittest.TestCase):
    def test_invalid_questions(self):
        q = dict(id="x", stem="test", options=["a","b"], answer=0, tier=0)
        for patch in [{"id":""},{"stem":""},{"options":["a"," A "]},{"options":[]},{"answer":True},{"answer":-1},{"answer":2},{"tier":5},{"tier":True},{"rationales":["a"]},{"options":[1,2]}]:
            with self.subTest(patch=patch):
                self.assertTrue(validate_questions([dict(q, **patch)]))
        for value in [None, {}, [], [None], [q,q]]:
            with self.subTest(value=value):
                self.assertTrue(validate_questions(value))
    def test_svg_rejections(self):
        for body in ['<script/>','<image/>','<rect onclick="x"/>','<rect style="x"/>','<rect href="x"/>','<rect fill="url(x)"/>','<rect unknown="x"/>','<foreignObject/>']:
            with self.subTest(body=body):
                self.assertTrue(validate_svg('<svg xmlns="http://www.w3.org/2000/svg">'+body+'</svg>'))
        for value in ['<svg/>','<','<!DOCTYPE svg><svg/>','x'*250001,None]:
            self.assertTrue(validate_svg(value))
    def test_order(self):
        for counts in [[1,1,1,1,1],[8,1,0,0,0],[4,4,4,4,4],[0,0,0,0,0],[2,3,4,5,6]]:
            items=[dict(id=f"{t}-{i}",tier=t) for t,n in enumerate(counts) for i in range(n)]
            original=items[:]
            result=interleave(items,42)
            self.assertEqual(items,original)
            self.assertEqual(result,interleave(items,42))
            self.assertCountEqual([x["id"] for x in result],[x["id"] for x in items])
            self.assertEqual(sum(a["tier"]==b["tier"] for a,b in zip(result,result[1:])),max(0,2*max(counts)-sum(counts)-1))
        with self.assertRaises(ValueError):
            interleave([{"tier":9}])
    def test_examples(self):
        self.assertEqual(validate_questions(json.loads(Path("examples/medical-questions.json").read_text())),[])
        self.assertEqual(validate_svg(Path("examples/diagram.svg").read_text()),[])
    def test_references(self):
        for source,known,expected in [("[1, 2]",[1],[2]),("[2][2]",[],[2]),("none",[],[]),("[1]",[1],[])]:
            self.assertEqual(validate_references(source,known),expected)
    def test_cli(self):
        from imed_toolkit.cli import main
        self.assertEqual(main(["validate","questions","examples/questions.json"]),0)
        self.assertEqual(main(["validate","svg","missing-file.svg"]),2)
