# 2026 Advent of code, day 3 part 1
# source: https://adventofcode.com/2026
#
# A square is four trees on the corners of a grid-aligned square.
# The horizontal and vertical distance must be the same.
# Trees on the edges do not matter. Only the four corners do.

import os


class Square:
    """A grid-aligned square: top-left corner plus the side length."""

    def __init__(self, top_row, left_column, side):
        self.top_row = top_row
        self.left_column = left_column
        self.side = side

    def corners(self):
        bottom_row = self.top_row + self.side
        right_column = self.left_column + self.side
        return (
            (self.top_row, self.left_column),
            (self.top_row, right_column),
            (bottom_row, self.left_column),
            (bottom_row, right_column),
        )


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
        columns_on_row = {}
        for row, column in self.trees:
            if row not in columns_on_row:
                columns_on_row[row] = []
            columns_on_row[row].append(column)

        total = 0
        for top_row, columns in columns_on_row.items():
            columns.sort()
            # Two trees on this row are the top edge.
            # The side length is the distance between them.
            for left_index, left_column in enumerate(columns):
                for right_column in columns[left_index + 1:]:
                    side = right_column - left_column
                    square = Square(top_row, left_column, side)
                    if self.has_tree_at_every_corner(square):
                        total += 1
        return total


def clear_console():
    os.system('clear')
    print('< .... AoC 2026 Day 3, part 1 .... >')
    print()
    return


def get_the_data():
    # read the test puzzle input
    #file_name = 'day3_2026_test_puzzle_input.txt'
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
