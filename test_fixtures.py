import unittest
from fixtures import generate, CATEGORIES, STATUSES

class FixturesTests(unittest.TestCase):
    def test_repeatable(self):
        self.assertEqual(list(generate("demo", 5)), list(generate("demo", 5)))

    def test_seed_changes_data(self):
        self.assertNotEqual(list(generate("a", 5)), list(generate("b", 5)))

    def test_unique_and_bounds(self):
        data = list(generate("demo", 200))
        self.assertEqual(len({r["id"] for r in data}), 200)
        for r in data:
            self.assertIn(r["category"], CATEGORIES)
            self.assertIn(r["status"], STATUSES)
            self.assertTrue(1 <= r["quantity"] <= 100)

    def test_prefix_stable(self):
        self.assertEqual(list(generate("same", 5)), list(generate("same", 10))[:5])

    def test_invalid(self):
        for count in (-1, True, 1.2, 100001):
            with self.subTest(count=count), self.assertRaises(ValueError):
                list(generate("a", count))

    def test_zero(self):
        self.assertEqual(list(generate("demo", 0)), [])

if __name__ == "__main__":
    unittest.main()
