import unittest
from invoice_payment_allocation_coverage import run
fixture = {'paid': [{'currency': 'EUR', 'minor_units': 100}], 'allocated': [{'currency': 'EUR', 'minor_units': 85}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'currencies': [{'currency': 'EUR', 'paid': 100, 'allocated': 85, 'unallocated': 15}]})
    
    def test_allocation_without_remittance_remains_unknown(self):
        r=run({"paid":[],"allocated":[{"currency":"USD","minor_units":1}]})
        self.assertIsNone(r["currencies"][0]["unallocated"])
