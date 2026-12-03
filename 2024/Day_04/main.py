import os
import re

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

WORD = "XMAS"
CROSS_WORD = "MAS"

INCREMENT_DIRECTIONS = [
    (1, 0),     # Right
    (-1, 0),    # Left
    (0, 1),     # Up
    (0, -1),    # Down
    (1, 1),     # Up Right
    (1, -1),    # Down Right
    (-1, 1),    # Up Left
    (-1, -1),   # Down Left
]

def search_direction(grid, start_row, start_column, row_increment, column_increment):
    cur_row = start_row
    cur_column = start_column
    
    row_length = len(grid[0])
    column_length = len(grid)
    
    for word_index in range(1, len(WORD)):
        cur_row += row_increment
        cur_column += column_increment
        
        if ((cur_row < 0) or (cur_row >= row_length) or 
         (cur_column < 0) or (cur_column >= column_length) or 
         (WORD[word_index] != grid[cur_row][cur_column])):
            return 0
    
    return 1

def search_all_directions(grid, start_row, start_column):
    num_words = 0
    
    for direction in INCREMENT_DIRECTIONS:
        num_words += search_direction(grid, start_row, start_column, direction[1], direction[0])
        
    return num_words

def find_instances(grid, letter):
    possible_indexes = []
    
    for row in range(0, len(grid)):
        x_indexes = re.finditer(f"{letter}", grid[row])
        
        for column in x_indexes:
            possible_indexes.append((row, column.start())) 
            
    return possible_indexes

def find_words(grid):
    possible_indexes = find_instances(grid, WORD[0])
    
    num_word = 0
    for possible_index in possible_indexes:
        num_word += search_all_directions(grid, possible_index[0], possible_index[1])
    
    return num_word

def search_cross(grid, start_row, start_column):
    num_words = 0
    row_length = len(grid[0])
    column_length = len(grid)
    ascending_cross = False 
    decending_cross = False
    
    # Check Out Of Bounds
    if ((start_row <= 0) or (start_row >= row_length - 1) or 
     (start_column <= 0) or (start_column >= column_length - 1)):
        return 0
         
    # Check Bottom Left - Top Right
    if (((grid[start_row-1][start_column-1] == CROSS_WORD[0]) or (grid[start_row-1][start_column-1] == CROSS_WORD[2])) and 
        ((grid[start_row+1][start_column+1] == CROSS_WORD[0]) or (grid[start_row+1][start_column+1] == CROSS_WORD[2])) and
         (grid[start_row-1][start_column-1] != grid[start_row+1][start_column+1])):
        ascending_cross = True
    
    # Check Top Left - Bottom Right
    if (((grid[start_row-1][start_column+1] == CROSS_WORD[0]) or (grid[start_row-1][start_column+1] == CROSS_WORD[2])) and 
        ((grid[start_row+1][start_column-1] == CROSS_WORD[0]) or (grid[start_row+1][start_column-1] == CROSS_WORD[2])) and
         (grid[start_row-1][start_column+1] != grid[start_row+1][start_column-1])):
       decending_cross = True
    
    if ascending_cross and decending_cross:
        num_words = 1
    
    return num_words

# Only implemented for 3 length words
def find_cross(grid):
    possible_indexes = find_instances(grid, CROSS_WORD[1])
    
    num_word = 0
    for possible_index in possible_indexes:
        num_word += search_cross(grid, possible_index[0], possible_index[1])
        
    return num_word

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
    num_word = find_words(data)
    print("Part 1 Answer:", num_word)
    
    ### Part 2
    num_cross = find_cross(data)
    print("Part 2 Answer:", num_cross)
    
    print("End")

if __name__ == "__main__":
    main()