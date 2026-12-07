import os
import re

from dataclasses import dataclass
from enum import Enum
from typing import Self

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

SIGN_MAP = {"+": 1, "-": -1}

class InstructionType(Enum):
    AT = 1
    FROM = 2
    BETWEEN =  3

@dataclass
class Location: 
    x: int = None 
    y: int = None

    def __add__(self, other: Self):
        return Location(x=self.x + other.x, y=self.y + other.y)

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

def read_instructions(raw_instructions: list[str]) -> dict[str, NodeInfo]:
    parsed_instructions: dict[str, NodeInfo] = {}

    for instruction in raw_instructions:
        name = re.search(r"^(\w+)", instruction).group()

        # Parse instruction
        if re.search(r"is at", instruction):
            re_match = re.search(r"^\w+ is at (\d+),(\d+)", instruction)
            x = int(re_match.group(1))
            y = int(re_match.group(2))

            new_instruction = Instruction(instruction_type=InstructionType.AT)
        # X is +X,-Y from Y
        elif re.search(r"from", instruction):
            re_match = re.search(r"^\w+ is (.)(\d+),(.)(\d+) from (\w+)", instruction)
            delta_x = SIGN_MAP[re_match.group(1)]*int(re_match.group(2))
            delta_y = SIGN_MAP[re_match.group(3)]*int(re_match.group(4))

            rel_pos = Location(x=delta_x, y=delta_y)
            new_instruction = Instruction(instruction_type=InstructionType.FROM, rel_node=re_match.group(5), rel_pos=rel_pos)
        # X is between Y and Z
        elif re.search(r"between", instruction):
            re_match = re.search(r"^\w+ is between (\w+) and (\w+)", instruction)
    
            new_instruction = Instruction(instruction_type=InstructionType.BETWEEN, rel_node=re_match.group(1), rel_node_2=re_match.group(2))
        else: 
            raise ValueError(f"Invalid Instruction {instruction}")

        # Common operations
        new_instruction.instruction_text = instruction

        # Add new instruction to node
        if name not in parsed_instructions:
            parsed_instructions[name] = NodeInfo([new_instruction])
        else:
            parsed_instructions[name].instructions.append(instruction)

    return parsed_instructions

def get_position(node: str, instructions: dict[str, NodeInfo]) -> Location:
    # If we already found the position of the node, return it
    if instructions[node].location:
        return instructions[node].location

    for instruction in instructions[node].instructions:
        if instruction.instruction_type == InstructionType.AT:
            # This type of instruction always gives us an answer, can perform operation and end loop
            re_match = re.search(r"^\w+ is at (\d+),(\d+)", instruction.instruction_text)
            x = int(re_match.group(1))
            y = int(re_match.group(2))
            instructions[node].location = Location(x=x, y=y)
            break
        elif instruction.instruction_type == InstructionType.FROM:
            rel_pos = get_position(instruction.rel_node, instructions)
            instructions[node].location = rel_pos + instruction.rel_pos
            break
        elif instruction.instruction_type == InstructionType.BETWEEN:
            rel_pos_1 = get_position(instruction.rel_node, instructions)
            rel_pos_2 = get_position(instruction.rel_node_2, instructions)
            instructions[node].location = (rel_pos_1 + rel_pos_2)/2
            break
        else: 
            raise ValueError(f"Invalid Instruction Type {instruction.instruction_type}")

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
    # position = get_position("NQMQK", instructions)
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()