import unittest
from shop.pricing import final_price_cents


class TestPricingIntegration(unittest.TestCase):
    def test_multiple_items_scenario(self):
        items = [
            (1500, 0, 20),   
            (2000, 10, 20),  
            (500, 50, 10),   
        ]
        total = sum(final_price_cents(*args) for args in items)
        self.assertEqual(total, 1800 + 2160 + 275)

    def test_large_numbers(self):
        self.assertEqual(final_price_cents(1_000_000, 0, 20), 1_200_000)

    def test_chain_of_calculations(self):
        price = 1000
        price = final_price_cents(price, discount_percent=10, tax_percent=0)   
        price = final_price_cents(price, discount_percent=0, tax_percent=20)    
        self.assertEqual(price, 1080)


if __name__ == "__main__":
    unittest.main()