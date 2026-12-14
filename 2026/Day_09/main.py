import os
import re

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input_1.txt"
# INPUT_FILE = "test_input_2.txt"
# INPUT_FILE = "test_input_3.txt"

OBSTRUCTION = "#"
DAMAGED_TRACE = "."
VERTICAL_TRACE = "|"
HORIZONTAL_TRACE = "-"
DR_TRACE = "F"
DL_TRACE = "7"
UR_TRACE = "L"
UL_TRACE = "J"

COST_LIST = {VERTICAL_TRACE:2, HORIZONTAL_TRACE:3, DR_TRACE:5, DL_TRACE:7, UR_TRACE:11, UL_TRACE:13}

# Will just use a global var to make our parameter lists shorter
motherboard: list[list[str]] = []

def calculate_cost() -> int:
    cost = 0

    for row_i, row in enumerate(motherboard):
        for column_i, trace in enumerate(row):
            if trace in COST_LIST:
                cost += COST_LIST[trace]*(1 + row_i + 1000*column_i)

    return cost

def is_blocked(row: int, column: int) -> bool:
    # Bound check
    if row < 0 or column < 0 or row >= len(motherboard) or column >= len(motherboard[row]):
        return True

    return motherboard[row][column] == OBSTRUCTION

def faces_right(row: int, column: int) -> bool:
    if is_blocked(row, column):
        return False

    # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
    if motherboard[row][column] == DAMAGED_TRACE:
        return None

    trace = motherboard[row][column]
    return trace == DR_TRACE or trace == UR_TRACE or trace == HORIZONTAL_TRACE

def faces_left(row: int, column: int) -> bool:
    if is_blocked(row, column):
        return False

    if motherboard[row][column] == DAMAGED_TRACE:
        return None

    trace = motherboard[row][column]
    return trace == DL_TRACE or trace == UL_TRACE or trace == HORIZONTAL_TRACE

def faces_up(row: int, column: int) -> bool:
    if is_blocked(row, column):
        return False

    if motherboard[row][column] == DAMAGED_TRACE:
        return None

    trace = motherboard[row][column]
    return trace == UR_TRACE or trace == UL_TRACE or trace == VERTICAL_TRACE

def faces_down(row: int, column: int) -> bool:
    if is_blocked(row, column):
        return False

    if motherboard[row][column] == DAMAGED_TRACE:
        return None

    trace = motherboard[row][column]
    return trace == DR_TRACE or trace == DL_TRACE or trace == VERTICAL_TRACE

def fix_trace_basic(row: int, column: int) -> bool:
    global motherboard

    fixed_trace = True
    # Check for forced connections, blocks
    if (faces_right(row, column-1) and faces_left(row, column+1)) or\
       (faces_down(row-1, column) == False and faces_up(row+1, column) == False): #and not is_blocked(row, column-1) and not is_blocked(row, column+1)):
            motherboard[row][column] = HORIZONTAL_TRACE
    elif (faces_down(row-1, column) and faces_up(row+1, column))or\
         (faces_right(row, column-1) == False and faces_left(row, column+1) == False):# and not is_blocked(row-1, column) and not is_blocked(row+1, column)):
            motherboard[row][column] = VERTICAL_TRACE
    elif (faces_left(row, column+1) and faces_up(row+1, column))or\
         (faces_right(row, column-1) == False and faces_down(row-1, column) == False):# and not is_blocked(row, column+1) and not is_blocked(row+1, column)):
            motherboard[row][column] = DR_TRACE
    elif (faces_right(row, column-1) and faces_up(row+1, column))or\
         (faces_left(row, column+1) == False and faces_down(row-1, column) == False):# and not is_blocked(row, column-1) and not is_blocked(row+1, column)):
            motherboard[row][column] = DL_TRACE
    elif (faces_left(row, column+1) and faces_down(row-1, column))or\
         (faces_right(row, column-1) == False and faces_up(row+1, column) == False):# and not is_blocked(row, column+1) and not is_blocked(row-1, column)):
            motherboard[row][column] = UR_TRACE
    elif (faces_right(row, column-1) and faces_down(row-1, column))or\
         (faces_left(row, column+1) == False and faces_up(row+1, column) == False):# and not is_blocked(row, column-1) and not is_blocked(row-1, column)):
            motherboard[row][column] = UL_TRACE
    else:
         fixed_trace = False

    return fixed_trace

def fix_trace_advanced(row: int, column: int) -> bool:
    global motherboard

    fixed_trace = fix_trace_basic(row, column)

    # Try to account for the single loop 
    if not fixed_trace:
        if is_blocked(row-1, column) and is_blocked(row+1, column):
            motherboard[row][column] = HORIZONTAL_TRACE

    return fixed_trace

def fix_motherboard_basic():
    global motherboard

    # Track if we fixed the board at all in the latest iteration
    board_changed = True

    while board_changed:
        board_changed = False

        for row_i, row in enumerate(motherboard):
            for column_i, trace in enumerate(row):
                if trace == DAMAGED_TRACE:
                    trace_fixed = fix_trace_basic(row_i, column_i)

                    if trace_fixed:
                         board_changed = True

def fix_motherboard_advanced():
    global motherboard
    
    # Track if we fixed the board at all in the latest iteration
    board_changed = True

    while board_changed:
        board_changed = False

        for row_i, row in enumerate(motherboard):
            for column_i, trace in enumerate(row):
                if trace == DAMAGED_TRACE:
                    trace_fixed = fix_trace_advanced(row_i, column_i)

                    if trace_fixed:
                        board_changed = True

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into List
    global motherboard
    with open(file_path, 'r') as file:
        motherboard = [list(line.rstrip()) for line in file]
    
    ### Part 1
    fix_motherboard_basic()
    cost = calculate_cost()

    print("Part 1 Answer:", cost)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()