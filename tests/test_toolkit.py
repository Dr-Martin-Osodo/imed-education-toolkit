import unittest
from toolkit import validate_svg, validate_questions, interleave, validate_references

class ToolkitTests(unittest.TestCase):
    def test_svg(self):
        self.assertEqual(validate_svg('<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10"/></svg>'), [])
        self.assertTrue(validate_svg('<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>'))
        self.assertTrue(validate_svg('<!DOCTYPE svg><svg/>'))
    def test_questions(self):
        q = dict(id="demo-1", stem="Which number is even?", options=["1","2"], answer=1, tier=0)
        self.assertEqual(validate_questions([q]), [])
        self.assertTrue(validate_questions([q,q]))
        self.assertTrue(validate_questions([dict(q, answer=5)]))
    def test_interleave(self):
        items = [{"id":i,"tier":i%2} for i in range(8)]
        result = interleave(items, seed=7)
        self.assertEqual(sorted(x["id"] for x in result), list(range(8)))
        self.assertTrue(all(a["tier"]!=b["tier"] for a,b in zip(result,result[1:])))
    def test_references(self):
        self.assertEqual(validate_references("Example [1,3]", [1,2]), [3])
