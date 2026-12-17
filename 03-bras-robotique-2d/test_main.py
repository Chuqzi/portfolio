import unittest
from main import forward,inverse
class TestArm(unittest.TestCase):
    def test_two_solutions(self):
        for elbow in (1,-1):
            x,y=forward(1,.7,*inverse(1,.7,1,.8,elbow));self.assertAlmostEqual(x,1);self.assertAlmostEqual(y,.8)
    def test_reach(self): self.assertAlmostEqual(forward(1,.7,0,0)[0],1.7)
    def test_outside(self):
        with self.assertRaises(ValueError): inverse(1,.7,2,0)
    def test_inside(self):
        with self.assertRaises(ValueError): inverse(1,.7,0,0)
    def test_boundary(self): self.assertAlmostEqual(inverse(1,.7,1.7,0)[1],0)

if __name__=='__main__': unittest.main()
