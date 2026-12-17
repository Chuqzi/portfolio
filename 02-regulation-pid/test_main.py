import unittest
from main import PID,simulate,metrics
class TestPID(unittest.TestCase):
    def test_convergence(self): self.assertLess(metrics(simulate())['erreur_finale'],.02)
    def test_saturation(self): self.assertTrue(all(0<=r[3]<=2 for r in simulate()))
    def test_p_only(self): self.assertGreater(metrics(simulate(1,0,0))['erreur_finale'],.4)
    def test_antiwindup(self):
        p=PID();p.step(10,.1);self.assertEqual(p.integral,0)
    def test_invalid(self):
        with self.assertRaises(ValueError): simulate(dt=0)

if __name__=='__main__': unittest.main()
