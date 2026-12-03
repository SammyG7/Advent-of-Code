import os

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    data = pd.read_fwf(file_path, header=None)
    
    left = data[0].sort_values().reset_index(drop=True)
    right = data[1].sort_values().reset_index(drop=True)
    
    distance = abs(left - right).sum()
    
    print("Part 1 Answer:", distance)
    
    amount = left.map(right.value_counts())
    
    similarity_score = (left * amount).sum()
    
    print("Part 2 Answer:", similarity_score)
    
    print("End")

if __name__ == "__main__":
    main()