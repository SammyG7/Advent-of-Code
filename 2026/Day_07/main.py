import os
import re

from dataclasses import dataclass
from enum import IntEnum
from typing import Self

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_2.txt"

SIGN_MAP = {"+": 1, "-": -1}

class InstructionType(IntEnum):
    AT = 1
    FROM = 2
    REV_FROM = 3
    BETWEEN = 4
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
    # If we already found the position of the node, return it
    if instructions[node].location:
        return instructions[node].location

    # If this node is already in the call stack and we haven't found the location yet, return
    if node in call_stack:
        return None

    for instruction in instructions[node].instructions:
        if instruction.instruction_type == InstructionType.FROM:
            # If we are about to get stuck in a loop, move to the next instruction
            # if instruction.rel_node in call_stack:
            #     continue

            rel_pos = get_position(instruction.rel_node, instructions, call_stack + [node])

            if rel_pos:
                instructions[node].location = rel_pos + instruction.rel_pos
                break
        elif instruction.instruction_type == InstructionType.BETWEEN:
            rel_pos_1 = None
            rel_pos_2 = None

            # If we are about to get stuck in a loop, skip
            # if instruction.rel_node not in call_stack:
            rel_pos_1 = get_position(instruction.rel_node, instructions, call_stack + [node])
            # if instruction.rel_node_2 not in call_stack:
            rel_pos_2 = get_position(instruction.rel_node_2, instructions, call_stack + [node])

            if rel_pos_1 and rel_pos_2:
                instructions[node].location = (rel_pos_1 + rel_pos_2)/2
                break
        elif instruction.instruction_type == InstructionType.REV_FROM:
            # If we are about to get stuck in a loop, move to the next instruction
            # if instruction.rel_node in call_stack:
            #     continue

            rel_pos = get_position(instruction.rel_node, instructions, call_stack + [node])

            if rel_pos:
                instructions[node].location = rel_pos - instruction.rel_pos # TODO Double check order here
                break 
        elif instruction.instruction_type == InstructionType.REV_BETWEEN:
            # If we are about to get stuck in a loop, move to the next instruction
            # if (instruction.rel_node in call_stack):
            #     continue

            rel_pos_main = get_position(instruction.rel_node, instructions, call_stack + [node])

            # if not rel_pos and instruction.rel_node_2 not in call_stack :
            rel_pos_other = get_position(instruction.rel_node_2, instructions, call_stack + [node])

            
            if rel_pos_main and rel_pos_other:
                instructions[node].location = rel_pos_main*2 - rel_pos_other
                # If neither are set, we have no way of determining how far we are from the specified node
                # Since we are just finding the average anyways, we will return the same position

                # Can't be relied on, skip
                # if instructions[instruction.rel_node_2].location == None:
                    # instructions[node].location = rel_pos
                    # instructions[instruction.rel_node_2].location = rel_pos
                    # continue

                    # Link for updates
                    # instructions[node].conected_locations.add(instruction.rel_node_2)
                    # instructions[instruction.rel_node_2].conected_locations.add(node)
                # If the other node does have a position, set this one to a value that will average out to rel_pos
                # elif instructions[instruction.rel_node_2].location != rel_pos:
                    # instructions[node].location = rel_pos*2 - instructions[instruction.rel_node_2].location
                # If the other location exists and matches, we can set directly
                # else:
                    # instructions[node].location = rel_pos
                    # instructions[node].location = rel_pos*2 - instructions[instruction.rel_node_2].location

                break

        else: 
            raise ValueError(f"Invalid Instruction Type {instruction.instruction_type}")

    # # Check if we failed to find the location
    # if not instructions[node].location:
    #     raise RuntimeError("Oops")
    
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
    # position == None
    # while position == None:
    #     print("Iterate")
    position = get_position("X", instructions)
    print(f"Part 2 Answer: {position.x},{position.y}")
    
    print("End")

if __name__ == "__main__":
    main()