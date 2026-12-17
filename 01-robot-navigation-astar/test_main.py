import unittest
from main import astar
class TestAstar(unittest.TestCase):
    def test_shortest(self):
        path,_=astar(['...','.#.','...'],(0,0),(2,2))
        self.assertEqual(len(path),5)
        self.assertNotIn((1,1),path)
    def test_unreachable(self):
        self.assertEqual(astar(['.#.'],(0,0),(2,0))[0],[])
    def test_same(self):
        self.assertEqual(astar(['.'],(0,0),(0,0))[0],[(0,0)])
    def test_invalid(self):
        with self.assertRaises(ValueError): astar(['#'],(0,0),(0,0))
    def test_dijkstra(self):
        grid=['.....','.###.','.....']
        self.assertEqual(len(astar(grid,(0,1),(4,1))[0]),len(astar(grid,(0,1),(4,1),False)[0]))

if __name__=='__main__': unittest.main()
