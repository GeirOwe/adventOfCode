# 2026 Advent of code, day 3 part 2
# source: https://adventofcode.com/2026
#
# A square is four trees, one on each corner.
# The square may be rotated. It does not have to line up with the grid.
#
# Pick two trees as one side. Turn that step 90 degrees left to find
# the other two corners. The same square can be built from any of its
# four corners, so count it only from the corner closest to the top-left.

import os


class Square:
    """One side between two trees, plus the two corners a left turn reaches."""

    def __init__(self, start, end):
        start_row, start_column = start
        end_row, end_column = end
        row_step = end_row - start_row
        column_step = end_column - start_column

        # (row_step, column_step) turned 90 degrees left.
        # Right and down are the positive directions.
        turn_row = -column_step
        turn_column = row_step

        self._corners = (
            start,
            end,
            (end_row + turn_row, end_column + turn_column),
            (start_row + turn_row, start_column + turn_column),
        )

    def corners(self):
        return self._corners

    def starts_at_first_corner(self):
        # First means smallest row, then smallest column.
        return self._corners[0] == min(self._corners)


class TreeMap:
    """The map, remembered as the positions that contain a tree."""

    def __init__(self, lines):
        self.trees = set()
        for row, line in enumerate(lines):
            for column, cell in enumerate(line):
                if cell == '#':
                    self.trees.add((row, column))

    def has_tree_at_every_corner(self, square):
        for row, column in square.corners():
            if (row, column) not in self.trees:
                return False
        return True

    def count_squares(self):
        total = 0
        for start in self.trees:
            for end in self.trees:
                if start == end:
                    continue
                square = Square(start, end)
                if not square.starts_at_first_corner():
                    continue
                if self.has_tree_at_every_corner(square):
                    total += 1
        return total


def clear_console():
    os.system('clear')
    print('< .... AoC 2026 Day 3, part 2 .... >')
    print()
    return


def get_the_data():
    # read the test puzzle input
    # file_name = 'day3_2026_test_puzzle_input.txt'
    # read the puzzle input
    file_name = 'day3_2026_puzzle_input.txt'

    data_list = []
    with open(file_name, 'r') as the_data:
        for element in the_data:
            data_list.append(element.strip())
    return data_list


def process_the_data(the_data):
    tree_map = TreeMap(the_data)
    return tree_map.count_squares()


def start_the_engine():
    the_data = get_the_data()
    value_x = process_the_data(the_data)
    print('number of squares -> ', value_x, '\n')
    return


if __name__ == '__main__':
    clear_console()
    start_the_engine()
