import os
import math
import itertools

from dataclasses import dataclass
from typing import Self

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

# @dataclass
# class Location:
#     row: int 
#     column: int

@dataclass
class Node:
    row: int 
    column: int 
    g: int = math.inf # Cost from start to this cell
    h: int = math.inf # Heuristic cost from this cell to destination
    neighbours: list[Self] = None
    parent_node: Self = None # Used to reconstruct path

    def f(self):
        # Total cost of the cell (g + h)
        return self.g + self.h

    def __lt__(self, other: Self):
        # Compare total costs for inequality operations
        return self.f() < other.f()

    def __eq__(self, other: Self):
        # Compare position for equality operations
        return self.row == other.row and self.column == other.column

@dataclass
class PathfinderInputs:
    start_nodes: list[Node]
    end_nodes: list[Node]
    node_map: list[list[Node]]

def manhatten_distance(node_1: Node, node_2: Node) -> int:
    return abs(node_1.row - node_2.row) + abs(node_1.column - node_2.column)

def get_inputs(maze: list[str], open_char = ".", blocked_char = "#", start_char = "@", end_char = "S") -> PathfinderInputs:
    node_map: list[list[Node]] = []
    start_nodes = []
    end_nodes = []

    # Create node map
    for row_i in range(len(maze)):
        node_map.append([])

        for col_i in range(len(maze[0])):
            node_map[row_i].append(Node(row=row_i, column=col_i, neighbours=[]))

    for row_i, row in enumerate(maze):
        for column_i, char in enumerate(row):
            # Check if we are on a valid node
            if char == blocked_char:
                continue

            cur_node = node_map[row_i][column_i]

            # Check if the node is a start or end node
            if char == start_char:
                start_nodes.append(cur_node)
            elif char == end_char:
                end_nodes.append(cur_node)

            # Find neighbours
            neighbour_positions = [(row_i-1, column_i), (row_i+1, column_i), (row_i, column_i-1), (row_i, column_i+1)]
            for neighbour in neighbour_positions:
                neighbour_row = neighbour[0]
                neighbour_col = neighbour[1]

                # Check if neighbour is valid
                if (neighbour_row >= 0 and neighbour_row < len(maze) and 
                    neighbour_col >= 0 and neighbour_col < len(maze[0]) and 
                    maze[neighbour_row][neighbour_col] != blocked_char):
                        neighbour_node = node_map[neighbour_row][neighbour_col]
                        cur_node.neighbours.append(neighbour_node)

    return PathfinderInputs(start_nodes=start_nodes, end_nodes=end_nodes, node_map=node_map)

def reconstruct_path(node: Node) -> int:
    distance = 0
    cur_node = node
    path = []

    while cur_node.parent_node:
        distance += 1

        if cur_node.parent_node.row < cur_node.row:
            path = ["D"] + path 
        elif cur_node.parent_node.row > cur_node.row:
            path = ["U"] + path 
        elif cur_node.parent_node.column < cur_node.column:
            path = ["R"] + path 
        else:
            path = ["L"] + path 

        cur_node = cur_node.parent_node

    return distance, path

def A_star(start: Node, end: Node, heuristic: callable = manhatten_distance) -> int:
    # Initialize start and create lists
    start.g = 0
    start.h = heuristic(start, end)

    open_list = [start]
    closed_list = []
    distance = math.inf
    path = None

    # Loop until we run out of nodes
    while open_list != []:
        # Get node with lowest total cost (f)
        open_list.sort()
        cur_node = open_list[0]

        # Check if we are done
        if cur_node == end:
            distance, path = reconstruct_path(cur_node)
            break
        else:
            # Move from open list to closed
            open_list = open_list[1:]
            closed_list.append(cur_node)

        # Check neighbours
        for neighbour in cur_node.neighbours:
            if neighbour in closed_list:
                continue

            tentative_g = cur_node.g + heuristic(cur_node, neighbour)

            if neighbour not in open_list:
                open_list.append(neighbour)
            elif tentative_g > neighbour.g:
                continue

            neighbour.parent_node = cur_node
            neighbour.g = tentative_g
            neighbour.h = heuristic(neighbour, end)

    return distance, path

def find_minimum(solutions: list[list[int]]) -> int:
    # permutations = list(itertools.permutations(range(len(solutions[0]))))

    # minimum = math.inf
    # for permutation in permutations:
    #     cur_sum = 0
    #     for i in range(len(solutions)):
    #         cur_sum += solutions[i][permutation[i]]

    #     if cur_sum < minimum:
    #         minimum = cur_sum

    minimum = 0
    for i in range(len(solutions)):
        minimum += solutions[i][i]

    return minimum

def find_common_path(solutions: list[str]) -> str:
    pass

def solve_maze(maze: list[str]) -> int:
    inputs = get_inputs(maze)

    distance_solutions: list[list[int]] = []
    path_solutions: list[str] = []
    for start in inputs.start_nodes:
        distance_solutions.append([])

        for end in inputs.end_nodes:
            distance, path = A_star(start, end)
            distance_solutions[-1].append(distance)

            if path:
                path_solutions.append(path)

    minimum = find_minimum(distance_solutions)
    find_common_path(path_solutions)
    return minimum

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into List
    data = []
    with open(file_path, 'r') as file:
        maze = []
        for line in file:
            if line.strip() == "":
                data.append(maze)
                maze = []
            else:
                maze.append(line.rstrip())

        data.append(maze)
    
    ### Part 1
    solution = 1
    for maze in data:
        distance = solve_maze(maze)
        solution *= distance
        
    print("Part 1 Answer:", solution)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()