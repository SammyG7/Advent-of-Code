import os
import re

import pandas as pd

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

def parse_grid(grid):
    sum = 0
    
    for row in range(0, len(grid)):
        numbers = re.finditer(r"\d+", grid[row])
        
        for number in numbers:
            adjacent_symbol = check_adjacent_cells(number.start(), row, number.end() - number.start())
            
            if adjacent_symbol:
                sum += int(number.group(0))
    
    return sum

def check_adjacent_cells(x, y, length, grid):
    row_length = len(grid[0])
    
    # Avoid Out of Bound
    if x == 0:
        x = 1
        length -= 1
    elif x + length == row_length:
        length -= 1
        
    # Check Row Above
    
    # Check Current Row
    
    # Check Row Below
    return False

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into List
    data = ""
    with open(file_path, 'r') as file:
        data = [line.rstrip() for line in file]
    
    ### Part 1
    sum = parse_grid(data)
    
    print("Part 1 Answer:", 0)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()