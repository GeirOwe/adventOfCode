import unittest
from pathlib import Path

from day1_2026 import process_the_data
from day1_part2_2026 import process_the_data as process_part2


class TestProcessTheData(unittest.TestCase):
    def test_multiplies_three_most_common_ids(self):
        data = ["57", "76", "43", "57", "43", "57", "76", "43", "57", "76", "99"]
        self.assertEqual(process_the_data(data), 186276)

    def test_multiplies_available_ids_for_small_or_empty_input(self):
        self.assertEqual(process_the_data(["01", "02", "01"]), 2)
        self.assertEqual(process_the_data([]), 1)

    def test_ties_follow_first_appearance(self):
        self.assertEqual(process_the_data(["2", "3", "5", "7"]), 30)


class TestPartTwo(unittest.TestCase):
    def test_multiplies_three_least_common_ids_from_example(self):
        data = Path(__file__).with_name("day1_2026_test_puzzle_input.txt").read_text(
            encoding="utf-8"
        ).splitlines()
        self.assertEqual(process_part2(data), 193050)

    def test_ties_follow_first_appearance(self):
        self.assertEqual(process_part2(["7", "11", "13", "17"]), 1001)

    def test_multiplies_available_ids_for_small_or_empty_input(self):
        self.assertEqual(process_part2(["3", "2", "3"]), 6)
        self.assertEqual(process_part2([]), 1)


if __name__ == "__main__":
    unittest.main()
