import os
import re
import itertools


INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

def perform_instruction(display: int, instruction: str) -> int:
    # Check format for possible instructions
    if re.search(r"^\[\d*\]$", instruction): #[A]
        value: str = re.search(r"^\[(\d*)\]$", instruction).group(1)
        if display == 0:
            display = int(value)
        else:
            display = int(str(display) + value)

    elif re.search(r"^\[\*\d*\]$", instruction): #[*A]
        value: str = re.search(r"^\[\*(\d*)\]$", instruction).group(1)
        display *= int(value)
    elif re.search(r"^\[/\d*\]$", instruction): #[/A]
        value: str = re.search(r"^\[/(\d*)\]$", instruction).group(1)
        display = display//int(value)
    elif re.search(r"^\[\d*->\d*\]$", instruction): #[A->B]
        full_match = re.search(r"^\[(\d*)->(\d*)\]$", instruction)
        value_1 = full_match.group(1)
        value_2 = full_match.group(2)
        display = int(str(display).replace(value_1, value_2))
    elif instruction == "[oct]":
        # oct() makes a string prepended with "0o"
        display = int(oct(display)[2:]) 
    elif instruction == "[bksp]":
        if len(str(display)) == 1:
            display = 0
        else:
            display = int(str(display)[:-1]) 
    else:
        raise RuntimeError("How did we get here?")
    
    return display

def perform_all_combinations(instructions: list[str], max_instructions: int) -> int:
    # Started trying to find all combinations manually, but there's no way I'll be
    # better than itertools
    instructions_combos = []
    for i in range(1, max_instructions+1):
        instructions_combos.extend(list(itertools.product(instructions, repeat=i)))

    possible_numbers: list[int] = []
    for instruction_combo in instructions_combos:
        display = 0
        for instruction in instruction_combo:
            display = perform_instruction(display, instruction)

        if display not in possible_numbers:
            possible_numbers.append(display)

    return sum(possible_numbers)

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into String
    data = ""
    with open(file_path, 'r') as file:
        data = file.read()

    instructions = data.split(" ")
    
    ### Part 1
    total = perform_all_combinations(instructions, 3)
    print("Part 1 Answer:", total)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()