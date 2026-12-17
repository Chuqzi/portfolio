import unittest
from main import estimate,Phase
class TestEnergy(unittest.TestCase):
    def test_constant(self): self.assertAlmostEqual(estimate([Phase('test',60,10)],10,2,1,0)['autonomie_h'],2)
    def test_capacity(self):
        p=[Phase('test',60,10)]
        self.assertAlmostEqual(estimate(p,10,4)['autonomie_h'],2*estimate(p,10,2)['autonomie_h'])
    def test_efficiency(self): self.assertLess(estimate([Phase('test',60,10)],10,2,.5)['autonomie_h'],estimate([Phase('test',60,10)],10,2,1)['autonomie_h'])
    def test_invalid(self):
        with self.assertRaises(ValueError): estimate([Phase('test',-1,10)],10,2)
    def test_weighted(self): self.assertAlmostEqual(estimate([Phase('a',30,0),Phase('b',30,20)],10,2,1,0)['puissance_moyenne_W'],10)

if __name__=='__main__': unittest.main()
