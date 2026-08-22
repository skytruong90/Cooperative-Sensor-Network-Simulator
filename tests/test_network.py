import unittest
from network import simulate,metrics
class Tests(unittest.TestCase):
    def test_repeatable(self): self.assertEqual(simulate(3,3,2),simulate(3,3,2))
    def test_row_count(self): self.assertEqual(len(simulate(4,5)),20)
    def test_metric_range(self): self.assertTrue(0<=metrics(simulate(3,5),3)['coverage_fraction']<=1)
if __name__=='__main__': unittest.main()
