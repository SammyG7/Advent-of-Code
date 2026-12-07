import os
import re

from dataclasses import dataclass

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

SIGN_MAP = {"+": 1, "-": -1}

@dataclass
class Location: 
    x: int = None 
    y: int = None

@dataclass
class NodeInfo:
    instruction: str
    location: Location = None

def read_instructions(raw_instructions: list[str]) -> dict[str, NodeInfo]:
    parsed_instructions = {}

    for instruction in raw_instructions:
        name = re.search(r"^(\w+)", instruction).group()
        parsed_instructions[name] = NodeInfo(instruction)
        pass 

    return parsed_instructions

def get_position(node: str, instructions: dict[str, NodeInfo]) -> Location:
    # If we already found the position of the node, return it
    if instructions[node].location:
        return instructions[node].location

    # X is at X,Y
    if re.search(r"is at", instructions[node].instruction):
        re_match = re.search(r"^\w+ is at (\d+),(\d+)", instructions[node].instruction)
        x = int(re_match.group(1))
        y = int(re_match.group(2))

        instructions[node].location = Location(x=x, y=y)
    # X is +X,-Y from Y
    elif re.search(r"from", instructions[node].instruction):
        re_match = re.search(r"^\w+ is (.)(\d+),(.)(\d+) from (\w+)", instructions[node].instruction)
        delta_x = SIGN_MAP[re_match.group(1)]*int(re_match.group(2))
        delta_y = SIGN_MAP[re_match.group(3)]*int(re_match.group(4))
        rel_pos = get_position(re_match.group(5), instructions)

        instructions[node].location = Location(x=rel_pos.x + delta_x, y=rel_pos.y + delta_y)
    # X is between Y and Z
    elif re.search(r"between", instructions[node].instruction):
        re_match = re.search(r"^\w+ is between (\w+) and (\w+)", instructions[node].instruction)
        rel_pos_1 = get_position(re_match.group(1), instructions)
        rel_pos_2 = get_position(re_match.group(2), instructions)

        instructions[node].location = Location(x=(rel_pos_1.x + rel_pos_2.x)/2, y=(rel_pos_1.y + rel_pos_2.y)/2)
    else: 
        raise ValueError(f"Invalid Instruction {instructions[node].instruction}")

    return instructions[node].location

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
    instructions = read_instructions(data)
    position = get_position("SHOVEL", instructions)
    print(f"Part 1 Answer: {position.x},{position.y}")
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()