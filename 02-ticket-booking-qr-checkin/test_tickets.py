import unittest
from tickets import BoxOffice

class TestBoxOffice(unittest.TestCase):
    def setUp(self): self.box = BoxOffice("Gig", 3, {"General": 20, "VIP": 50})
    def test_booking_issues_unique_codes(self):
        ts = self.box.book("Ada", "General", 2)
        self.assertEqual(len({t.code for t in ts}), 2)
    def test_capacity_enforced(self):
        with self.assertRaises(ValueError): self.box.book("Ada", "General", 4)
    def test_check_in_once_only(self):
        t = self.box.book("Ada")[0]
        self.assertTrue(self.box.check_in(t.code)["ok"])
        self.assertFalse(self.box.check_in(t.code)["ok"])
    def test_unknown_code(self):
        self.assertFalse(self.box.check_in("TKT-XXXX")["ok"])
if __name__ == "__main__": unittest.main()
