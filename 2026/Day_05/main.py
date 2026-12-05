import os
import re

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

NO_MAX = -1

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

def perform_all_instructions(instructions: list[str], max_instructions: int = NO_MAX, max_size: int = NO_MAX) -> int:
    # Track all possible values that can be reached with n instructions
    possible_values = [0]

    num_instructions = 0
    while True:
        num_instructions += 1
        found_new = False

        # Perform each intruction on every number that has been reached with (n-1) ibstructions
        # Specific combinations of instructions don't matter, just which numbers could have been reached
        new_possible_values = []
        for instruction in instructions:
            for value in possible_values:
                new_val = perform_instruction(value, instruction)

                if new_val not in possible_values and (max_size == NO_MAX or len(str(new_val)) <= max_size):
                    new_possible_values.append(new_val)
                    found_new = True
        
        # Set() to remove duplicates, easier to do here than checking as they're put in
        possible_values.extend(set(new_possible_values))

        if (max_instructions != NO_MAX and num_instructions >= max_instructions) or found_new == False:
            break

    return sum(possible_values)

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
    total = perform_all_instructions(instructions, max_instructions=3)
    print("Part 1 Answer:", total)
    
    ### Part 2
    total = perform_all_instructions(instructions, max_size=4)
    print("Part 2 Answer:", total)
    
    print("End")

if __name__ == "__main__":
    main()