import os
import copy

from dataclasses import dataclass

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

VALID_TRACES = [VERTICAL_TRACE, HORIZONTAL_TRACE, DR_TRACE, DL_TRACE, UR_TRACE, UL_TRACE]
RIGHT_TRACES = [DR_TRACE, UR_TRACE, HORIZONTAL_TRACE]
LEFT_TRACES = [DL_TRACE, UL_TRACE, HORIZONTAL_TRACE]
UP_TRACES = [UR_TRACE, UL_TRACE, VERTICAL_TRACE]
DOWN_TRACES = [DR_TRACE, DL_TRACE, VERTICAL_TRACE]

COST_LIST = {VERTICAL_TRACE:2, HORIZONTAL_TRACE:3, DR_TRACE:5, DL_TRACE:7, UR_TRACE:11, UL_TRACE:13}

@dataclass
class Trace:
    possible_values: list[str]
    row: int
    column: int

def calculate_cost(motherboard: list[list[Trace]]) -> int:
    cost = 0

    for row_i, row in enumerate(motherboard):
        for column_i, trace in enumerate(row):
            if len(trace.possible_values) == 1 and trace.possible_values[0] in COST_LIST:
                cost += COST_LIST[trace.possible_values[0]]*(1 + row_i + 1000*column_i)

    return cost

def is_blocked(motherboard: list[list[Trace]], row: int, column: int) -> bool:
    # Bound check
    if row < 0 or column < 0 or row >= len(motherboard) or column >= len(motherboard[row]):
        return True

    return motherboard[row][column].possible_values[0] == OBSTRUCTION

def trace_matches(motherboard: list[list[Trace]], row: int, column: int, value_list: list[str]):
    # Will only be checking for non-blocked values. If blocked, then this is false
    if is_blocked(motherboard, row, column):
        return False

    all_matches = True
    no_matches = True
    trace = motherboard[row][column]
    for possible_value in trace.possible_values:
        if possible_value not in value_list:
            all_matches = False
        else:
            no_matches = False

    if all_matches:
        return_val = True
    elif no_matches:
        return_val = False
    else:
        # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
        return_val = None 

    return return_val

# def faces_right(motherboard: list[list[Trace]], row: int, column: int) -> bool:
#     # # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
#     # if len(motherboard[row][column].possible_values) > 1:
#     #     return None
#     # if is_blocked(row, column):
#     #     return False

#     # trace = motherboard[row][column].possible_values[0]
#     # return trace == DR_TRACE or trace == UR_TRACE or trace == HORIZONTAL_TRACE
#     return trace_equals(motherboard, row, column, [DR_TRACE, UR_TRACE, HORIZONTAL_TRACE])

# def faces_left(motherboard: list[list[Trace]], row: int, column: int) -> bool:
#     # # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
#     # if len(motherboard[row][column].possible_values) > 1:
#     #     return None
#     # if is_blocked(row, column):
#     #     return False

#     # trace = motherboard[row][column].possible_values[0]
#     # return trace == DL_TRACE or trace == UL_TRACE or trace == HORIZONTAL_TRACE
#     return trace_equals(motherboard, row, column, [DL_TRACE, UL_TRACE, HORIZONTAL_TRACE])

# def faces_up(motherboard: list[list[Trace]], row: int, column: int) -> bool:
#     # # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
#     # if len(motherboard[row][column].possible_values) > 1:
#     #     return None
#     # if is_blocked(row, column):
#     #     return False

#     # trace = motherboard[row][column].possible_values[0]
#     # return trace == UR_TRACE or trace == UL_TRACE or trace == VERTICAL_TRACE
#     return trace_equals(motherboard, row, column, [UR_TRACE, UL_TRACE, VERTICAL_TRACE])

# def faces_down(motherboard: list[list[Trace]], row: int, column: int) -> bool:
#     # We will be using None as a "maybe" bool return. Is a bit insane but don't @ me
#     # if len(motherboard[row][column].possible_values) > 1:
#     #     return None
#     # if is_blocked(row, column):
#     #     return False

#     # trace = motherboard[row][column]
#     # return trace == DR_TRACE or trace == DL_TRACE or trace == VERTICAL_TRACE
#     return trace_equals(motherboard, row, column, [DR_TRACE, DL_TRACE, VERTICAL_TRACE])

# def fix_trace_basic(motherboard: list[list[Trace]], trace: Trace) -> bool:
#     fixed_trace = True
#     row = trace.row
#     column = trace.column

#     # Check for forced connections, blocks
#     if (faces_right(row, column-1) and faces_left(row, column+1)) or\
#        (faces_down(row-1, column) == False and faces_up(row+1, column) == False): #and not is_blocked(row, column-1) and not is_blocked(row, column+1)):
#             motherboard[row][column].possible_values = [HORIZONTAL_TRACE]
#     elif (faces_down(row-1, column) and faces_up(row+1, column))or\
#          (faces_right(row, column-1) == False and faces_left(row, column+1) == False):# and not is_blocked(row-1, column) and not is_blocked(row+1, column)):
#             motherboard[row][column].possible_values = [VERTICAL_TRACE]
#     elif (faces_left(row, column+1) and faces_up(row+1, column))or\
#          (faces_right(row, column-1) == False and faces_down(row-1, column) == False):# and not is_blocked(row, column+1) and not is_blocked(row+1, column)):
#             motherboard[row][column].possible_values = [DR_TRACE]
#     elif (faces_right(row, column-1) and faces_up(row+1, column))or\
#          (faces_left(row, column+1) == False and faces_down(row-1, column) == False):# and not is_blocked(row, column-1) and not is_blocked(row+1, column)):
#             motherboard[row][column].possible_values = [DL_TRACE]
#     elif (faces_left(row, column+1) and faces_down(row-1, column))or\
#          (faces_right(row, column-1) == False and faces_up(row+1, column) == False):# and not is_blocked(row, column+1) and not is_blocked(row-1, column)):
#             motherboard[row][column].possible_values = [UR_TRACE]
#     elif (faces_right(row, column-1) and faces_down(row-1, column))or\
#          (faces_left(row, column+1) == False and faces_up(row+1, column) == False):# and not is_blocked(row, column-1) and not is_blocked(row-1, column)):
#             motherboard[row][column].possible_values = [UL_TRACE]
#     else:
#          fixed_trace = False

#     return fixed_trace

def remove_traces(current_traces: list[str], comparison_list: list[str], keep_only=False) -> list[str]:
    fixed_list = []

    for trace in current_traces:
        if (trace not in comparison_list) and (not keep_only):
            fixed_list.append(trace)
        elif (trace in comparison_list) and keep_only:
            fixed_list.append(trace)

    return fixed_list

def find_possible_traces(motherboard: list[list[Trace]], trace: Trace) -> Trace:
    possible_traces = [VERTICAL_TRACE, HORIZONTAL_TRACE, DR_TRACE, DL_TRACE, UR_TRACE, UL_TRACE]
    row = trace.row
    column = trace.column

    # Remove blocked traces
    if trace_matches(motherboard, row+1, column, UP_TRACES) == False:
        possible_traces = remove_traces(possible_traces, DOWN_TRACES)
    elif trace_matches(motherboard, row+1, column, UP_TRACES) == True:
        possible_traces = remove_traces(possible_traces, DOWN_TRACES, keep_only=True) 
    
    if trace_matches(motherboard, row-1, column, DOWN_TRACES) == False:
        possible_traces = remove_traces(possible_traces, UP_TRACES)
    elif trace_matches(motherboard, row-1, column, DOWN_TRACES) == True:
        possible_traces = remove_traces(possible_traces, UP_TRACES, keep_only=True) 

    if trace_matches(motherboard, row, column+1, LEFT_TRACES) == False:
        possible_traces = remove_traces(possible_traces, RIGHT_TRACES)
    elif trace_matches(motherboard, row, column+1, LEFT_TRACES) == True:
        possible_traces = remove_traces(possible_traces, RIGHT_TRACES, keep_only=True) 

    if trace_matches(motherboard, row, column-1, RIGHT_TRACES) == False:
        possible_traces = remove_traces(possible_traces, LEFT_TRACES)
    elif trace_matches(motherboard, row, column-1, RIGHT_TRACES) == True:
        possible_traces = remove_traces(possible_traces, LEFT_TRACES, keep_only=True) 

    # return Trace(possible_values=possible_traces, row=row, column=column)
    return possible_traces

def fix_motherboard_basic(motherboard: list[list[Trace]]) -> bool:
    # Track if the board is possible to solve
    board_valid = True

    # Track if we fixed the board at all in the latest iteration
    board_changed = True

    # Loop until we run out of fixes, or we can prove the board is unfixable
    while board_changed and board_valid:
        board_changed = False

        for row_i, row in enumerate(motherboard):
            for column_i, trace in enumerate(row):
                # Will assume that if trace is damaged, we'll only have one value here
                # if trace.possible_values[0] == DAMAGED_TRACE:
                # Check if trace hasn't been narrowed down to a single possibility
                if len(trace.possible_values) != 1:
                    # trace_fixed = fix_trace_basic(motherboard, trace)
                    new_possible_traces = find_possible_traces(motherboard, trace)

                    # Check if there are no possible traces
                    if len(new_possible_traces) == 0:
                        board_valid = False
                        break
                    # Check if we narrowed down the possibilities any more
                    elif len(new_possible_traces) < len(trace.possible_values):
                        board_changed = True
                        trace.possible_values = new_possible_traces

                    # if trace_fixed:
                    #      board_changed = True
    return board_valid

# def copy_motherboard(motherboard: list[list[Trace]]) -> list[list[Trace]]:
#     # Shallow copy so we can modify one without

def check_single_connection(motherboard: list[list[Trace]]) -> bool:
    # Check if the motherboard forms a single continuous path
    # connected_nodes = [[False]*len(motherboard[0]) for _ in range(len(motherboard))]
    connected_nodes: list[list[bool]] = []

    # Mark blocked nodes as connected
    for row_i, row in enumerate(motherboard):
        connected_nodes.append([])
        for column_i, trace in enumerate(row):
            if trace.possible_values[0] == OBSTRUCTION:
                connected_nodes[-1].append(True)
            else:
                connected_nodes[-1].append(False)
            

    nodes_to_check: list[tuple[int, int]] = [(0, 0)]
    connected_nodes[0][0] = True

    while len(nodes_to_check) > 0:
        # Save the row and column, then remove the current node from the queue
        row = nodes_to_check[0][0]
        column = nodes_to_check[0][1]
        nodes_to_check = nodes_to_check[1:]

        node = motherboard[row][column]

        # Check Neighbours. If there are multiple possible configurations, include all
        possible_neighbours: list[Trace] = []

        for node_val in node.possible_values:
            if node_val in UP_TRACES:
                possible_neighbours.append(motherboard[row-1][column])
            if node_val in DOWN_TRACES:
                possible_neighbours.append(motherboard[row+1][column])
            if node_val in LEFT_TRACES:
                possible_neighbours.append(motherboard[row][column-1])
            if node_val in RIGHT_TRACES:
                possible_neighbours.append(motherboard[row][column+1])

        # Add any unchecked neighbours to the queue
        for neighbour in possible_neighbours:
            if connected_nodes[neighbour.row][neighbour.column] == False:
                connected_nodes[neighbour.row][neighbour.column] = True
                nodes_to_check.append((neighbour.row, neighbour.column))

    # Check for any unconnected nodes
    all_connected = True
    for row in connected_nodes:
        for connection_status in row:
            if connection_status == False:
                all_connected = False
                break

    return all_connected

def motherboard_filled(motherboard: list[list[Trace]]) -> bool:
    filled = True

    for row in motherboard:
        for trace in row:
            if len(trace.possible_values) != 1:
                filled = False
                break 

    return filled

def motherboard_complete(motherboard: list[list[Trace]]) -> bool:
    complete = motherboard_filled(motherboard) 

    if complete:
        complete = check_single_connection(motherboard)

    return complete

def try_all_traces(motherboard: list[list[Trace]], trace: Trace) -> bool:
    # If there is only one possible trace value, we are done
    if len(trace.possible_values) == 1:
        return False

    # Loop through each of the possible values
    valid_values = []
    board_complete = False
    for value in trace.possible_values:
        # Deep copy to avoid modifying both
        temp_motherboard = copy.deepcopy(motherboard)

        # Override the matching trace
        temp_motherboard[trace.row][trace.column].possible_values = [value]

        # Try to fix
        board_valid = fix_motherboard_basic(temp_motherboard)

        if board_valid:
            board_complete = fix_motherboard_advanced(temp_motherboard)

        if board_complete:
            motherboard = temp_motherboard
            

        # if board_valid:
        #     valid_values.append(value)

    # Check if we narrowed down our possibilities
    # board_changed = False
    # if len(valid_values) < len(trace.possible_values):
    #     board_changed = True
    #     trace.possible_values = valid_values

    # return board_changed
    return board_complete

def fix_motherboard_advanced(motherboard: list[list[Trace]]) -> tuple[bool, list[list[Trace]]]:
    if motherboard_complete(motherboard):
        return (True, motherboard)
    if motherboard_filled(motherboard):
        return (False, motherboard)
    if check_single_connection(motherboard) == False:
        return (False, motherboard)
    
    # We would've done this in part 1, but run a basic fix operation first
    # fix_motherboard_basic(motherboard)

    board_changed = True
    # while board_changed:
    # # Deep copy to avoid modifying both
    # temp_motherboard = copy.deepcopy(motherboard)

    # Fill out temp motherboard
    # Find trace to try
    trial_trace = None
    for row in motherboard:
        for trace in row:
            if len(trace.possible_values) > 1:
                trial_trace = trace
                break

        if trial_trace:
            break

    
            # board_complete = try_all_traces(motherboard, trace)

            # if board_complete:
            #     return board_complete

    board_complete = False
    # Try different values
    for value in trial_trace.possible_values:
        # Deep copy to avoid modifying both
        temp_motherboard = copy.deepcopy(motherboard)

        # Override the matching trace
        temp_motherboard[trace.row][trace.column].possible_values = [value]

        # Try to fix
        board_valid = fix_motherboard_basic(temp_motherboard)

        if board_valid:
            board_complete, new_motherboard = fix_motherboard_advanced(temp_motherboard)

        if board_complete:
            if new_motherboard:
                motherboard = new_motherboard
            else:
                motherboard = temp_motherboard
            break

    return board_complete, motherboard

    # Try to fill out more of the motherboard
    # fix_motherboard_basic(motherboard)
    # for row_i, row in enumerate(motherboard):
    #     for column_i, trace in enumerate(row):
    #         if trace == DAMAGED_TRACE:
    #             possible_values = find_possible_traces(row_i, column_i)
    #         else:
    #             possible_values = [trace]

    #         temp_motherboard[row_i][column_i] = Trace(possible_values=possible_values, row=row_i, column=column_i)
    
    # Track if we fixed the board at all in the latest iteration
    # board_changed = True

    # while board_changed:
    #     board_changed = False

    #     for row_i, row in enumerate(motherboard):
    #         for column_i, trace in enumerate(row):
    #             if trace == DAMAGED_TRACE:
    #                 trace = find_possible_traces(row_i, column_i)
    #             else:
def create_motherboard(data: list[str]) -> list[list[Trace]]:
    motherboard: list[list[Trace]] = []

    for row_i, row in enumerate(data):
        motherboard.append([])

        for column_i, val in enumerate(row): 
            if val == DAMAGED_TRACE:
                possible_vals = VALID_TRACES
            else:
                possible_vals = [val]

            motherboard[row_i].append(Trace(possible_values=possible_vals, row=row_i, column=column_i))  

    return motherboard     

def print_motherboard(motherboard: list[list[Trace]]):
    for row in motherboard:
        row_str = ""

        for trace in row: 
            if len(trace.possible_values) == 1:
                row_str += trace.possible_values[0]
            else:
                row_str += DAMAGED_TRACE

        print(row_str)

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into List
    data = []
    with open(file_path, 'r') as file:
        data = [list(line.rstrip()) for line in file]
    
    ### Part 1
    motherboard = create_motherboard(data)

    fix_motherboard_basic(motherboard)
    cost = calculate_cost(motherboard)

    print_motherboard(motherboard)
    print("Part 1 Answer:", cost)
    
    ### Part 2
    motherboard = fix_motherboard_advanced(motherboard)[1]
    cost = calculate_cost(motherboard)

    print_motherboard(motherboard)
    print("Part 2 Answer:", cost)
    
    print("End")

if __name__ == "__main__":
    main()