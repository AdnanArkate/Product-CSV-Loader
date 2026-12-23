import unittest
from loader import clean_and_validate


class TestProductLoader(unittest.TestCase):

    def test_valid_product(self):
        row = {
            "brand": "Apple",
            "model": "iPhone 15",
            "price": "799"
        }

        result = clean_and_validate(row)

        self.assertEqual(result, ("Apple", "iPhone 15", 799.0))

    def test_empty_brand(self):
        row = {
            "brand": "",
            "model": "iPhone 15",
            "price": "799"
        }

        self.assertIsNone(clean_and_validate(row))

    def test_empty_model(self):
        row = {
            "brand": "Apple",
            "model": "",
            "price": "799"
        }

        self.assertIsNone(clean_and_validate(row))

    def test_invalid_price(self):
        row = {
            "brand": "Apple",
            "model": "iPhone 15",
            "price": "abc"
        }

        self.assertIsNone(clean_and_validate(row))

    def test_negative_price(self):
        row = {
            "brand": "Apple",
            "model": "iPhone 15",
            "price": "-100"
        }

        self.assertIsNone(clean_and_validate(row))

    def test_zero_price(self):
        row = {
            "brand": "Apple",
            "model": "iPhone 15",
            "price": "0"
        }

        self.assertIsNone(clean_and_validate(row))


if __name__ == "__main__":
    unittest.main()