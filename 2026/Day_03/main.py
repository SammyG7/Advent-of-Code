import os

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input_1_01.txt"
# INPUT_FILE = "test_input_1_02.txt"
# INPUT_FILE = "test_input_1_03.txt"
# INPUT_FILE = "test_input_1_04.txt"
# INPUT_FILE = "test_input_1_05.txt"
# INPUT_FILE = "test_input_1_06.txt"
# INPUT_FILE = "test_input_1_07.txt"
# INPUT_FILE = "test_input_1_08.txt"
# INPUT_FILE = "test_input_1_09.txt"
# INPUT_FILE = "test_input_1_10.txt"
# INPUT_FILE = "test_input_2_01.txt"
# INPUT_FILE = "test_input_2_02.txt"
# INPUT_FILE = "test_input_2_03.txt"
# INPUT_FILE = "test_input_2_04.txt"
# INPUT_FILE = "test_input_2_05.txt"
# INPUT_FILE = "test_input_2_06.txt"
# INPUT_FILE = "test_input_2_07.txt"
# INPUT_FILE = "test_input_2_08.txt"

NODE_SYMBOL = "#"
EMPTY_SYMBOL = "."

def detect_squares(grid: list[str], top_row: int, left_column: int) -> int:
    num_squares = 0

    # Scan for potential top right node
    for right_column in range(left_column + 1, len(grid[top_row])):
        # We don't need to scan, squares have equal side lengths
        if grid[top_row][right_column] == NODE_SYMBOL:
            side_length = right_column - left_column

            if top_row + side_length < len(grid) and \
               grid[top_row + side_length][left_column] == NODE_SYMBOL and \
               grid[top_row + side_length][right_column] == NODE_SYMBOL:
                num_squares += 1

    return num_squares

def detect_rotated_squares(grid: list[str], first_row: int, first_column: int):
    num_squares = 0

    # The first node will be the "top left" node. Scan until we find a "top right" node,
    # with potential clockwise rotation
    for second_row in range(first_row, len(grid)):
        for second_column in range(first_column + 1, len(grid[second_row])):
            if grid[second_row][second_column] == NODE_SYMBOL:
                rise = second_row - first_row
                run = second_column - first_column

                # Rise and run will be swapped around here as we are rotating around the square
                third_row = second_row + run
                third_column = second_column - rise 

                fourth_row = third_row - rise 
                fourth_column = third_column - run 


                if third_row >= 0 and third_row < len(grid) and \
                   third_column >= 0 and third_column < len(grid[third_row]) and \
                   fourth_row >= 0 and fourth_row < len(grid) and \
                   fourth_column >= 0 and fourth_column < len(grid[fourth_row]) and \
                   grid[third_row][third_column] == NODE_SYMBOL and \
                   grid[fourth_row][fourth_column] == NODE_SYMBOL:
                    num_squares += 1

    return num_squares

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
    num_squares = 0
    for row in range(0, len(data)):
        for column in range(0, len(data[row])):
            # We have found a potential top left corner, start scan
            if data[row][column] == NODE_SYMBOL:
                num_squares += detect_squares(data, row, column)

    print("Part 1 Answer:", num_squares)
    
    ### Part 2
    num_squares = 0
    for row in range(0, len(data)):
        for column in range(0, len(data[row])):
            # We have found a potential top left corner, start scan
            if data[row][column] == NODE_SYMBOL:
                num_squares += detect_rotated_squares(data, row, column)

    print("Part 2 Answer:", num_squares)
    
    print("End")

if __name__ == "__main__":
    main()