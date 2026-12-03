import os
import re

import pandas as pd

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Pandas
    data = pd.read_csv(file_path, sep=" ", header=None)
    
    ## Read Into String
    data = ""
    with open(file_path, 'r') as file:
        data = file.read()
        
    ## Read Into List
    data = ""
    with open(file_path, 'r') as file:
        data = [line.rstrip() for line in file]
    
    ### Part 1
    print("Part 1 Answer:", 0)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()