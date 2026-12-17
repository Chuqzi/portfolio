import unittest
from main import detect,demo_values
class TestSensors(unittest.TestCase):
    def test_spike(self): self.assertTrue(detect([20]*20+[25])[-1][3])
    def test_constant(self): self.assertFalse(any(r[3] for r in detect([20]*40)))
    def test_negative_spike(self): self.assertTrue(detect([20]*20+[15])[-1][3])
    def test_recovery(self): self.assertFalse(detect([20]*20+[25,20])[-1][3])
    def test_reproducibility(self): self.assertEqual(demo_values(),demo_values())

if __name__=='__main__': unittest.main()
