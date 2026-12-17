import unittest

from day1_2026 import process_the_data


class TestProcessTheData(unittest.TestCase):
    def test_multiplies_three_most_common_ids(self):
        data = ["57", "76", "43", "57", "43", "57", "76", "43", "57", "76", "99"]
        self.assertEqual(process_the_data(data), 186276)

    def test_multiplies_available_ids_for_small_or_empty_input(self):
        self.assertEqual(process_the_data(["01", "02", "01"]), 2)
        self.assertEqual(process_the_data([]), 1)

    def test_ties_follow_first_appearance(self):
        self.assertEqual(process_the_data(["2", "3", "5", "7"]), 30)


if __name__ == "__main__":
    unittest.main()
