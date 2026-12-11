import os
import re

from dataclasses import dataclass
from enum import IntEnum
from typing import Self

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_2.txt"

SIGN_MAP = {"+": 1, "-": -1}

dead_ends = []

class InstructionType(IntEnum):
    AT = 1
    FROM = 2
    REV_FROM = 4
    BETWEEN = 3
    REV_BETWEEN = 5

@dataclass
class Location: 
    x: float = None 
    y: float = None

    def __add__(self, other: Self):
        return Location(x=self.x + other.x, y=self.y + other.y)

    def __sub__(self, other: Self):
        return Location(x=self.x - other.x, y=self.y - other.y)

    def __mul__(self, other: int):
        return Location(x=self.x*other, y=self.y*other)

    def __truediv__(self, other: int):
        return Location(x=self.x/other, y=self.y/other)

@dataclass 
class Instruction:
    instruction_type: InstructionType = None
    instruction_text: str = None
    # Relative node, used in "from" and "between" calculations
    rel_node: list[str] = None
    # Relative node 2, used in "between" calculations
    rel_node_2: list[str] = None
    # Position from relative node, used in "from" calculations
    rel_pos: list[Location] = None


@dataclass
class NodeInfo:
    instructions: list[Instruction]
    location: Location = None
    conected_locations = set()

def read_instructions(raw_instructions: list[str]) -> dict[str, NodeInfo]:
    parsed_instructions: dict[str, NodeInfo] = {}

    for instruction in raw_instructions:
        name = re.search(r"^(\w+)", instruction).group()

        # If node is new, create it 
        if name not in parsed_instructions:
            parsed_instructions[name] = NodeInfo([])

        # Parse instruction
        ## X is at +X,-Y
        if re.search(r"is at", instruction):
            re_match = re.search(r"^\w+ is at (\d+),(\d+)", instruction)
            x = float(re_match.group(1))
            y = float(re_match.group(2))

            # Create Instruction
            parsed_instructions[name].location = Location(x=x, y=y)
            parsed_instructions[name].instructions.append(Instruction(instruction_type=InstructionType.AT, instruction_text=instruction))
        ## X is +X,-Y from Y
        elif re.search(r"from", instruction):
            re_match = re.search(r"^\w+ is (.)(\d+),(.)(\d+) from (\w+)", instruction)
            delta_x = SIGN_MAP[re_match.group(1)]*float(re_match.group(2))
            delta_y = SIGN_MAP[re_match.group(3)]*float(re_match.group(4))
            rel_node_name = re_match.group(5)

            # Create Instruction
            rel_pos = Location(x=delta_x, y=delta_y)
            parsed_instructions[name].instructions.append(Instruction(instruction_type=InstructionType.FROM, rel_node=rel_node_name, rel_pos=rel_pos, instruction_text=instruction))

            # Create Reverse Instruction 
            rev_instruction = Instruction(instruction_type=InstructionType.REV_FROM, rel_node=name, rel_pos=rel_pos, instruction_text=instruction)
            if rel_node_name not in parsed_instructions: 
                parsed_instructions[rel_node_name] = NodeInfo([rev_instruction])
            else:
                parsed_instructions[rel_node_name].instructions.append(rev_instruction)
        ## X is between Y and Z
        elif re.search(r"between", instruction):
            re_match = re.search(r"^\w+ is between (\w+) and (\w+)", instruction)
            rel_node_1 = re_match.group(1)
            rel_node_2 = re_match.group(2)

            # Create Instruction
            parsed_instructions[name].instructions.append(Instruction(instruction_type=InstructionType.BETWEEN, rel_node=rel_node_1, rel_node_2=rel_node_2, instruction_text=instruction))

            # Create Reverse Instructions
            rev_instruction_1 = Instruction(instruction_type=InstructionType.REV_BETWEEN, rel_node=name, rel_node_2=rel_node_2, instruction_text=instruction)
            rev_instruction_2 = Instruction(instruction_type=InstructionType.REV_BETWEEN, rel_node=name, rel_node_2=rel_node_1, instruction_text=instruction)

            if rel_node_1 not in parsed_instructions: 
                parsed_instructions[rel_node_1] = NodeInfo([rev_instruction_1])
            else:
                parsed_instructions[rel_node_1].instructions.append(rev_instruction_1)

            if rel_node_2 not in parsed_instructions: 
                parsed_instructions[rel_node_2] = NodeInfo([rev_instruction_2])
            else:
                parsed_instructions[rel_node_2].instructions.append(rev_instruction_2)
        else: 
            raise ValueError(f"Invalid Instruction {instruction}")

    # Sort instructions by how easy they are to solve 
    for name in parsed_instructions:
        parsed_instructions[name].instructions = sorted(parsed_instructions[name].instructions, key=lambda x: int(x.instruction_type))

    return parsed_instructions

def get_position(node: str, instructions: dict[str, NodeInfo], call_stack: list[str] = []) -> Location:
    global dead_ends
    cur_dead_ends = dead_ends[:]

    # If we already found the position of the node, or are currently trying to find it, return
    # if instructions[node].location or (node in call_stack) or (node in dead_ends):
    #     return instructions[node].location

    if instructions[node].location or (node in dead_ends):
            return instructions[node].location

    for instruction in instructions[node].instructions:
        if instruction in call_stack:
            continue

        if instruction.instruction_type == InstructionType.FROM:
            rel_pos = get_position(instruction.rel_node, instructions, call_stack + [instruction])

            if rel_pos:
                instructions[node].location = rel_pos + instruction.rel_pos
                break
        elif instruction.instruction_type == InstructionType.BETWEEN:
            rel_pos_1 = None
            rel_pos_2 = None

            rel_pos_1 = get_position(instruction.rel_node, instructions, call_stack + [instruction])
            rel_pos_2 = get_position(instruction.rel_node_2, instructions, call_stack + [instruction])

            if rel_pos_1 and rel_pos_2:
                instructions[node].location = (rel_pos_1 + rel_pos_2)/2
                break
        elif instruction.instruction_type == InstructionType.REV_FROM:
            rel_pos = get_position(instruction.rel_node, instructions, call_stack + [instruction])

            if rel_pos:
                instructions[node].location = rel_pos - instruction.rel_pos
                break 
        elif instruction.instruction_type == InstructionType.REV_BETWEEN:
            rel_pos_main = get_position(instruction.rel_node, instructions, call_stack + [instruction])
            rel_pos_other = get_position(instruction.rel_node_2, instructions, call_stack + [instruction])

            if rel_pos_main and rel_pos_other:
                instructions[node].location = rel_pos_main*2 - rel_pos_other
                break
            elif rel_pos_main:
                instructions[node].location = rel_pos_main
                instructions[instruction.rel_node_2].location = rel_pos_main

        else: 
            raise ValueError(f"Invalid Instruction Type {instruction.instruction_type}")

    if instructions[node].location == None:
        dead_ends = cur_dead_ends + [node]
    else:
        dead_ends = []
    
    return instructions[node].location

def main():
    print("Start")

    global dead_ends
    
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
    position = None
    while position == None:
        print("Iterate")
        position = get_position("X", instructions)
        dead_ends = []

    print(f"Part 2 Answer: {position.x},{position.y}")
    
    print("End")

if __name__ == "__main__":
    main()