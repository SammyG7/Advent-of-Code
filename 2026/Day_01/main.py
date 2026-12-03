import os
import re

import pandas as pd

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
        
    ## Read Into List
    data = ""
    with open(file_path, 'r') as file:
        data = [line.rstrip() for line in file]
    
    ### Part 1
    counts = {}

    for num in data:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    # Sort keys by val
    sorted_keys = []
    for key in counts:
        inserted = False
        for i in range(0, len(sorted_keys)):
            if counts[key] > counts[sorted_keys[i]]:
                sorted_keys = sorted_keys[:i] + [key] + sorted_keys[i:]
                inserted = True
                break

        if not inserted:
            sorted_keys.append(key)

    answer = int(sorted_keys[0]) * int(sorted_keys[1]) * int(sorted_keys[2])
    print("Part 1 Answer:", answer)
    
    ### Part 2
    answer = int(sorted_keys[-1]) * int(sorted_keys[-2]) * int(sorted_keys[-3])
    print("Part 2 Answer:", answer)
    
    print("End")

if __name__ == "__main__":
    main()