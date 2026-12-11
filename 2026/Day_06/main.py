import os

from dataclasses import dataclass

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

@dataclass
class Node:
    value: str
    connections: list[str]
    row: int
    column: int

    # def __eq__(self, other):
    #     return self.value == other.value

def orient_grid(node_map: list[list[Node]], node_info: dict[str, list[str]], 
                ref_1: Node, ref_2: Node, ref_3: Node, target_node_val: str) -> Node:

    i = 0
    while True:
        # Get current positions of the 3 reference nodes
        node_1 = find_node(node_map, node_info, ref_1.value)
        node_2 = find_node(node_map, node_info, ref_2.value)
        node_3 = find_node(node_map, node_info, ref_3.value)

        # Check if rotation is correct
        if ((node_1.row < node_2.row) == (ref_1.row < ref_2.row)) and\
        ((node_1.column < node_2.column) == (ref_1.column < ref_2.column)) and\
        ((node_3.row < node_2.row) == (ref_3.row < ref_2.row)) and\
        ((node_3.column < node_2.column) == (ref_3.column < ref_2.column)) and\
        ((node_1.row < node_3.row) == (ref_1.row < ref_3.row)) and\
        ((node_1.column < node_3.column) == (ref_1.column < ref_3.column)):
            break

        # This rotates a 2D array clockwise. I won't pretend to understand, will need to look into it more 
        # https://stackoverflow.com/questions/8421337/rotating-a-two-dimensional-array-in-python
        node_map = list(zip(*node_map[::-1]))

        i += 1

        # If we have have done a full cycle, we will try flipping the grid and trying again
        if i > 3:
            i = 0
            for row in range(len(node_map)//2):
                for column in range(len(node_map[row])):
                    temp = node_map[row][column]
                    node_map[row][column] = node_map[len(node_map)-row-1][column]
                    node_map[len(node_map)-row-1][column] = temp

    # We will cheat a bit here and assume nodes 1 and are on different rows and columns
    real_run = abs(node_1.row - node_2.row)
    ref_run = abs(ref_1.row - ref_2.row)
    run_factor = ref_run/real_run 

    real_rise = abs(node_1.column - node_2.column)
    ref_rise = abs(ref_1.column - ref_2.column)
    rise_factor = ref_rise/real_rise 

    target_node = find_node(node_map, node_info, target_node_val)
    run = node_1.row - target_node.row
    rise = node_1.column - target_node.column

    return Node(target_node_val, None, ref_1.row - run*run_factor, ref_1.column - rise*rise_factor)    

def collect_node_data(data: list[str]) -> dict[str, list[str]]:
    all_nodes = {}

    for node_info in data:
        node_info = node_info.split("-")
        node = node_info[0]
        connections = node_info[1].split(",")

        # Will update all connections with new info
        if node not in all_nodes:
            all_nodes[node] = connections
        else:
            all_nodes[node].extend(connections)

        for connection in connections:
            if connection not in all_nodes:
                all_nodes[connection] = [node]
            else:
                all_nodes[connection].append(node)

    # Will be duplicates due to our lazy approach. Remove using sets
    for node in all_nodes:
        all_nodes[node] = list(set(all_nodes[node]))

    return all_nodes

def find_node(node_map: list[list[Node]], node_info: dict[str, list[str]], node_val: str) -> Node:
    found_node = None

    for row in range(len(node_map)):
        for column in range(len(node_map[row])):
            if node_map[row][column].value == node_val:
                found_node = Node(value=node_val, row=row, column=column, connections=node_info[node_val])
                break 
        
        if found_node:
            break 
    
    return found_node

def insert_node(node_map: list[list[Node]], node: Node) -> list[list[Node]]:
    # New Row
    if len(node_map) <= node.row:
        if node.column != 0:
            # Edge case I missd
            raise ValueError("I'm writing this when I should be sleeping")
        node_map.append([node])
    # End of existing row
    elif len(node_map[node.row]):
        node_map[node.row].append(node)
    else:
        # Seriously should be in bed
        raise ValueError("Hoping we don't get here")

    return node_map

def print_map(node_map: list[list[Node]]):
    for row in node_map:
        row_str = ""
        for node in row:
            row_str += f"{node.value}-"

        print(row_str[:-1])
        print("|")

def construct_map(node_info: dict[str, list[str]]):
    # Almost certainly not necessary to construct a physical map, but
    # its easier to work with
    
    # Search for corner node
    starting_node = None 
    for node in node_info:
        if len(node_info[node]) == 2:
            starting_node = Node(value=node, row=0, column=0, connections=node_info[node]) 
            break
    
    # Build map
    node_map = [[starting_node]]
    cur_node = starting_node
    while True:
        # del node_info[cur_node.value]
        # for connection in nodes[node]:
        # Will fix in a sec
        new_node_val = None 
        anchor_node = None
        for connection in cur_node.connections:
            found_node = find_node(node_map, node_info, connection)

            # If node not found, it is a new node to insert
            if found_node == None:
                new_node_val = connection
            # We are moving right and down. If the node is in that direction, it is our anchor
            elif found_node.row >= cur_node.row and found_node.column >= cur_node.column:
                anchor_node = found_node
        
        if new_node_val == None and anchor_node == None:
            break
        elif anchor_node == None:
            if len(node_map[0]) == 1:
                # If we couldn't find an anchor and the map is size 1, we must be at the start, and the positions
                # are arbitrary
                anchor_node = Node(value=cur_node.connections[0], row=cur_node.row, column=cur_node.column+1, connections=node_info[cur_node.connections[0]])
                new_node = Node(value=cur_node.connections[1], row=cur_node.row+1, column=cur_node.column, connections=node_info[cur_node.connections[1]])
                node_map = insert_node(node_map, anchor_node)
            # Otherwise we must be at the end of a row, place the new node below and continue
            else:
                new_node = Node(value=new_node_val, row=cur_node.row+1, column=cur_node.column, connections=node_info[new_node_val])
                node_map = insert_node(node_map, new_node)
                cur_node = node_map[cur_node.row+1][0]
                continue
        # If we couldn't find a new node, we are either done with the row or the map
        elif new_node_val == None:
            # If there is a value right or below, keep going. Otherwise end
            if len(node_map[cur_node.row]) > cur_node.column + 1:
                cur_node = node_map[cur_node.row][cur_node.column+1]
                continue
            elif len(node_map) > cur_node.row + 1:
                cur_node = node_map[cur_node.row + 1][0]
                continue 
            else:
                break
        # If we found a node to the right, the new node must go below
        elif anchor_node.row > cur_node.row:
            new_node = Node(value=new_node_val, row=cur_node.row, column=cur_node.column+1, connections=node_info[new_node_val])
        # Otherwise, node goes right
        else:
            new_node = Node(value=new_node_val, row=cur_node.row+1, column=cur_node.column, connections=node_info[new_node_val])

        node_map = insert_node(node_map, new_node)

        common_connection = None 
        for connection in anchor_node.connections:
            if connection in new_node.connections and connection != cur_node.value:
                common_connection = connection
                break

        # Complete the square
        fourth_node_row = max(anchor_node.row, new_node.row) 
        fourth_node_column = max(anchor_node.column, new_node.column) 
        fourth_node = Node(value=common_connection, row=fourth_node_row, column=fourth_node_column, connections=node_info[common_connection])
        node_map = insert_node(node_map, fourth_node)

        cur_node = node_map[cur_node.row][cur_node.column+1]

    return node_map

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
    nodes = collect_node_data(data)
    node_map = construct_map(nodes)
    print_map(node_map)

    middle_node = node_map[len(node_map)//2][len(node_map[0])//2]
    print("Part 1 Answer:", middle_node.value)
    
    ### Part 2
    # target_node = orient_grid(node_map, nodes, Node("1", None, 11, 20), Node("2", None, 10, 22), Node("3", None, 12, 20), "7")
    target_node = orient_grid(node_map, nodes, Node("1", None, 47, 30), Node("2", None, 29, 59), Node("3", None, 56, 35), "2026")
    print("Part 2 Answer:", f"{target_node.row},{target_node.column}")
    
    print("End")

if __name__ == "__main__":
    main()