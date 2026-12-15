"""Finite mathematical regressions; not proofs of general complexity theorems."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class FinalSix(unittest.TestCase):
    def test_fptas_rounding(self):
        for B in range(101):
            eps = Fraction(1, B+1)
            for opt in range(B+1):
                self.assertLess((1+eps)*opt, opt+1)
                self.assertEqual(int((1+eps)*opt), opt)

    def test_average_positive_moment(self):
        for n in range(1, 65):
            p = Fraction(1, 2**(n//2))
            self.assertEqual(p*2**n, 2**(n-n//2))
            self.assertLessEqual(p*p*2**n, 2)

    def test_ordered_pair_parity_star(self):
        for n in range(1, 9):
            edges = [(u,v) for u in range(n) for v in range(n) if u!=v]
            for charges in product((0,1), repeat=n):
                a = {e: charges[e[1]] if e[0]==0 else 0 for e in edges}
                actual = tuple(sum(a[e] for e in edges if v in e)%2 for v in range(n))
                self.assertEqual(actual[1:], charges[1:])
                self.assertEqual(actual==charges, sum(charges)%2==0)
                self.assertEqual(sum(actual)%2, 0)

    def test_endpoint_and_reduction_contract(self):
        patterns = [p for p in product((False,True), repeat=4) if any(p)]
        self.assertEqual(len(patterns), 15)
        self.assertTrue(all(any(p) for p in patterns))
        self.assertTrue(all(any(not p[i] for p in patterns) for i in range(4)))
        source = (ROOT/'figures/src/F23_atlas_maps.tex').read_text()
        self.assertIn('At least one adjacent inclusion is strict', source)
        self.assertIn('Logspace many-one', source)
        self.assertIn('box gives the many-one contract', source)
        self.assertNotIn('No adjacent strictness follows', source)

if __name__ == '__main__':
    unittest.main()
