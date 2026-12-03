import os
import re

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input_1_1.txt"
# INPUT_FILE = "test_input_1_2.txt"
# INPUT_FILE = "test_input_1_3.txt"
# INPUT_FILE = "test_input_1_4.txt"
# INPUT_FILE = "test_input_2_1.txt"
# INPUT_FILE = "test_input_2_2.txt"
# INPUT_FILE = "test_input_2_3.txt"
# INPUT_FILE = "test_input_2_4.txt"

PATH_SEQUENCE = "roygbv"

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into String
    program = ""
    with open(file_path, 'r') as file:
        program = file.read()
    
    ### Part 1
    distance = 0
    index = 0
    for node in program:
        while True:
            distance += 1

            # Find Current Pos on Path
            index += 1
            if index >= len(PATH_SEQUENCE):
                index = 0

            # Check Node
            if node == PATH_SEQUENCE[index]:
                break

    print("Part 1 Answer:", distance)
    
    ### Part 2
    total_distance = 0
    extra_distance = len(PATH_SEQUENCE)
    index = 0
    while len(program) > 0:
        # Loop around index
        if index < 0:
            index = len(PATH_SEQUENCE) - 1 
        elif index >= len(PATH_SEQUENCE):
            index = 0

        # Check for furthest node (starting with full loop)
        furthest_node = PATH_SEQUENCE[index]
        found_match = False

        for node in program:
            # If we find a matching node, remove it from the program, add the distance, and start again
            if node == furthest_node:
                found_match = True
                program = program.replace(node, "", 1)
                total_distance += extra_distance
                extra_distance = len(PATH_SEQUENCE)
                break 

        # If we don't find any matching nodes, move back 1 and try again
        if not found_match:
            index -= 1
            extra_distance -= 1


    print("Part 2 Answer:", total_distance)
    
    print("End")

if __name__ == "__main__":
    main()