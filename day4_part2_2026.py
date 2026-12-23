# 2026 Advent of code, day 4 part 2
# source: https://adventofcode.com/2026/day/4
#
# The document was never a list of barcodes. The newlines were accidental.
# Glue every line together and you get one very long barcode.
#
# The printer rules are the same as in part 1: repeat a short list of
# color instructions until the barcode is long enough. The cost is still
# the length of that list, and '?' may become any color.
#
# Example: joining the sample lines gives a 70-color barcode that can be
# printed from 16 instructions, such as "rrovbrgogryybvro".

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
        # Stop as soon as one slot is asked to print two different colors.
        # The joined barcode is 20_000 colors long, so this early exit
        # keeps the search fast without changing the answer.
        if len(known_colors_in_slot[slot]) > 1:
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
    print('< .... AoC 2026 Day 4, part 2 .... >')
    print()
    return


def get_the_data():
    # read the test puzzle input
    # file_name = 'day4_part2_2026_test_puzzle_input.txt'
    # read the puzzle input
    file_name = 'day4_2026_puzzle_input.txt'

    data_list = []
    with open(file_name, 'r') as the_data:
        for element in the_data:
            barcode_piece = element.strip()
            if barcode_piece:
                data_list.append(barcode_piece)
    return data_list


def process_the_data(the_data):
    # The newlines were a mistake. Join every piece into the real barcode.
    giant_barcode = ''.join(the_data)
    return fewest_instructions(giant_barcode)


def start_the_engine():
    the_data = get_the_data()
    value_x = process_the_data(the_data)
    print('fewest instructions -> ', value_x, '\n')
    return


if __name__ == '__main__':
    clear_console()
    start_the_engine()
