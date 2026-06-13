import unittest
from main import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):

    def test_no_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 1000,
                "new_index": 5000,
                "status": "Normal"
            }
        ]

        energy, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(energy, 4000)
        self.assertEqual(discount, 0)
        self.assertEqual(cost, 12000000)
    def test_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 60000,
                "status": "Normal"
            }
        ]
        energy, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(energy, 60000)
        self.assertEqual(discount, 3)
        self.assertEqual(cost, 174600000)
    def test_exact_threshold(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 50000,
                "status": "Normal"
            }
        ]
        energy, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(energy, 50000)
        self.assertEqual(discount, 3)
        self.assertEqual(cost, 145500000)

if __name__ == "__main__":
    unittest.main()