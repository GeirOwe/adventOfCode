# Dayx - 2026 Advent of code
# source: https://adventofcode.com/2026

import os
from pathlib import Path

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('< .... AoC 2026 Day X, part 1 .... >')
    print()
    return

def process_the_data(theData):
    #set initial position for the dataset
    totalScore = 42
    
    # The test input contains one integer per line.
    for theRow in theData:
        int(theRow)

    return totalScore

def get_the_data():
    #read the test puzzle input 
    input_path = Path(__file__).with_name('day1_2026_test_puzzle_input.txt')
    return input_path.read_text(encoding='utf-8').splitlines()

def start_the_engine():
    #get the data and read them into a list
    theData = get_the_data()
    
    #process the data and return the answer -> correct answer is: 12
    valueX = process_the_data(theData) 
    
    print('What would your total score be  -> ', valueX,'\n') 
    return 

#let's start
if __name__ == '__main__':
    clear_console()
    start_the_engine()