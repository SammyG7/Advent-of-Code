import os
import re
import numpy as np

import matplotlib.pyplot as plt

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

x_map = {"a":0, "b":1, "c":2, "d":3, "e":4}

def find_password(base_str: str, pass_start: int, pass_length: int) -> str:
    append_length = 1
    index = 0

    # Password start is 1 indexed, normalize to 0 index
    pass_start -= 1

    x = []
    y = []
    while len(base_str) <= pass_start + pass_length:
        substr = base_str[index:index+append_length]
        base_str += substr[::-1]

        append_length += 1
        index += 1

        # sum = 0
        # for val in substr:
        #     sum += x_map[val]
        # y.append(sum)
        y.append(x_map[substr[0]])
        x.append(index-1)

    # plt.scatter(x, y)
    # plt.show()

    # index_list = {"a":[], "b":[], "c":[], "d":[], "e":[]}
    # for i,c in enumerate(base_str):
    #     index_list[c].append(i)

    # print(index_list["a"])
    # print(index_list["b"])
    # print(index_list["c"])
    # print(index_list["d"])
    # print(index_list["e"])
    coefficients  = np.polyfit(x, y, 50)
    p = np.poly1d(coefficients)
    return base_str[pass_start:pass_start+pass_length]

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
    password = find_password(data[0][6:], 100000 + int(data[1][16:]), int(data[2][17:]))
    print("Part 1 Answer:", password)
    
    ### Part 2
    # password = find_password(data[0][6:], 100000000000000 + int(data[1][16:]), int(data[2][17:]))
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()