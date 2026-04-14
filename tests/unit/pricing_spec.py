import unittest
from shop.pricing import final_price_cents


class TestFinalPrice(unittest.TestCase):
    def test_basic_calculation(self):
        self.assertEqual(final_price_cents(1000, 0, 20), 1200)   
        self.assertEqual(final_price_cents(1000, 10, 20), 1080)  

    def test_discount_zero_and_hundred(self):
        self.assertEqual(final_price_cents(5000, 0, 10), 5500)   
        self.assertEqual(final_price_cents(5000, 100, 10), 0)    

    def test_tax_zero_and_hundred(self):
        self.assertEqual(final_price_cents(2000, 20, 0), 1600)   
        self.assertEqual(final_price_cents(2000, 0, 100), 4000)  

    def test_rounding(self):
        self.assertEqual(final_price_cents(1, 33, 25), 1)
        self.assertEqual(final_price_cents(2, 50, 10), 1)
        self.assertEqual(final_price_cents(3, 33, 33), 3)

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            final_price_cents("1000", 10, 20)
        with self.assertRaises(TypeError):
            final_price_cents(1000, "10", 20)
        with self.assertRaises(TypeError):
            final_price_cents(1000, 10, "20")
        with self.assertRaises(TypeError):
            final_price_cents(None, 10, 20)

    def test_negative_base_cents(self):
        with self.assertRaises(ValueError):
            final_price_cents(-100, 10, 20)

    def test_discount_out_of_range(self):
        with self.assertRaises(ValueError):
            final_price_cents(1000, -5, 20)
        with self.assertRaises(ValueError):
            final_price_cents(1000, 101, 20)

    def test_tax_out_of_range(self):
        with self.assertRaises(ValueError):
            final_price_cents(1000, 10, -5)
        with self.assertRaises(ValueError):
            final_price_cents(1000, 10, 101)


if __name__ == "__main__":
    unittest.main()