import unittest
from decimal import Decimal
from src.core import FilingMetric,operating_margin
class Tests(unittest.TestCase):
    def test_margin_and_evidence(self):
        a=FilingMetric("revenue","120","USD","2026","filing-a")
        b=FilingMetric("operating_costs","90","USD","2026","filing-b")
        r=operating_margin(a,b)
        self.assertEqual(r.margin,Decimal(".2500"))
        self.assertEqual(r.citations,("filing-a","filing-b"))
    def test_mismatched_period(self):
        with self.assertRaises(ValueError):
            operating_margin(FilingMetric("revenue","120","USD","2026","a"),FilingMetric("operating_costs","90","USD","2025","b"))
if __name__=="__main__": unittest.main()
