# Dayx - 2026 Advent of code
# source: https://adventofcode.com/2026

import os
from collections import Counter
from math import prod
from pathlib import Path

def clear_console():
    """Clear the terminal and display the puzzle heading."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print('< .... AoC 2026 Day X, part 2 .... >')
    print()
    return

def process_the_data(theData):
    """Multiply up to three least common IDs, breaking ties by first appearance."""
    counts = Counter(theData)
    least_common = sorted(counts, key=lambda id: counts[id])[:3]
    return prod(int(id) for id in least_common)

def get_the_data():
    """Read the puzzle input as a list of IDs, one per line."""
    #input_path = Path(__file__).with_name('day1_2026_test_puzzle_input.txt')
    input_path = Path(__file__).with_name('day1_2026_puzzle_input.txt')
    return input_path.read_text(encoding='utf-8').splitlines()

def start_the_engine():
    """Read the input, calculate the result, and print it."""
    theData = get_the_data()
    
    result = process_the_data(theData)
    
    print('Product of the three least common IDs -> ', result, '\n')
    return 

#let's start
if __name__ == '__main__':
    clear_console()
    start_the_engine()