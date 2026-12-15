import unittest

from data_qa.auditor import audit_tabular_records


class TestDataCleaning(unittest.TestCase):
    def test_flags_nulls_duplicates_and_outliers(self):
        rows = [
            {"id": "1", "email": "a@x.com", "amount": 10},
            {"id": "1", "email": "", "amount": 12},
            {"id": "3", "email": "c@x.com", "amount": 11},
            {"id": "4", "email": "d@x.com", "amount": 10},
            {"id": "5", "email": "e@x.com", "amount": 11},
            {"id": "6", "email": "f@x.com", "amount": 999},
        ]
        res = audit_tabular_records(rows, ["id", "email"], numeric_field="amount")
        self.assertFalse(res["clean"])
        self.assertEqual(res["missing_counts"]["email"], 1)
        self.assertEqual(res["duplicate_ids"], ["1"])
        self.assertEqual(res["outliers"], [999.0])


if __name__ == "__main__":
    unittest.main()
