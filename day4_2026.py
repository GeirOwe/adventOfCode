# 2026 Advent of code, day 4 part 1
# source: https://adventofcode.com/2026/day/4
#
# Each line is a damaged barcode of colors: r, o, y, g, b, v.
# A '?' means that color could not be read, so any color is allowed there.
#
# The printer repeats a short list of instructions until the barcode is long
# enough, then cuts the extra colors off. The cost is the number of
# instructions, so we want the shortest list that still matches every
# known color.
#
# Example: "rgbrgbrgbr" can be printed from just "rgb", because
# rgb + rgb + rgb + r is exactly that barcode. Cost: 3.

import os


def period_matches(barcode, period):
    """Return True if a repeating pattern of this length can reprint the barcode.

    Positions 0, period, 2*period, ... are all printed by the same instruction.
    The same is true for every other remainder: index % period.
    Those positions form one group, and every known color in the group
    must agree. A group may mix '?' with one color, because '?' accepts
    anything. Two different known colors in the same group is a clash.
    """
    # One set of known colors for each instruction slot.
    known_colors_in_slot = [set() for _ in range(period)]

    for index, color in enumerate(barcode):
        if color == '?':
            continue
        slot = index % period
        known_colors_in_slot[slot].add(color)

    # A slot can print only one color, so each set holds 0 or 1 colors.
    for colors in known_colors_in_slot:
        if len(colors) > 1:
            return False
    return True


def fewest_instructions(barcode):
    """Return the shortest instruction list that can reprint this barcode.

    Try period 1, then 2, then 3, ... The first period that fits is the
    cheapest. A period equal to the barcode length always works, because
    then each position is its own instruction and nothing has to repeat.
    """
    barcode_length = len(barcode)
    for period in range(1, barcode_length + 1):
        if period_matches(barcode, period):
            return period
    return barcode_length


def clear_console():
    os.system('clear')
    print('< .... AoC 2026 Day 4, part 1 .... >')
    print()
    return


def get_the_data():
    # read the test puzzle input
    # file_name = 'day4_2026_test_puzzle_input.txt'
    # read the puzzle input
    file_name = 'day4_2026_puzzle_input.txt'

    data_list = []
    with open(file_name, 'r') as the_data:
        for element in the_data:
            barcode = element.strip()
            if barcode:
                data_list.append(barcode)
    return data_list


def process_the_data(the_data):
    total = 0
    for barcode in the_data:
        total += fewest_instructions(barcode)
    return total


def start_the_engine():
    the_data = get_the_data()
    value_x = process_the_data(the_data)
    print('total instructions -> ', value_x, '\n')
    return


if __name__ == '__main__':
    clear_console()
    start_the_engine()
