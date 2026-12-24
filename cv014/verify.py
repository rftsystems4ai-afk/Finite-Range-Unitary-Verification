from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

ROOT=Path(__file__).resolve().parents[1]
def load(n):
    path=ROOT/f"cv{n:03d}"/"verify.py"
    spec=importlib.util.spec_from_file_location(f"cv{n:03d}",path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class Adversarial(unittest.TestCase):
    def test_duplicate_nodes(self):
        with self.assertRaises(ValueError):
            load(8).witness([F(0),F(0)],[F(0),F(1)])
    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            load(12).witness([F(0),F(1)],[F(0),F(2)])
    def test_zero_coupling(self):
        with self.assertRaises(ValueError):
            load(6).sharp(1,mu=F(0))
    def test_negative_degree(self):
        with self.assertRaises(ValueError):
            load(5).cheb(-1)
    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            load(9).residual_shape(2,F(0),F(1))
    def test_invalid_weights(self):
        with self.assertRaises(ValueError):
            load(13).budget(F(1,20),F(1,10),F(1,100),F(1,1000),[F(2)])
    def test_negative_quotient(self):
        self.assertFalse(load(7).certify([F(1),F(-2)],F(1,100))[0])

if __name__=="__main__":
    unittest.main(verbosity=2)
