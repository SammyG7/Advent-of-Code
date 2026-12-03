import os
import re

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_2.txt"

NUM_MAP = {
   "one" : "1", 
   "two" : "2", 
   "three" : "3", 
   "four" : "4", 
   "five" : "5", 
   "six" : "6", 
   "seven" : "7", 
   "eight" : "8",
   "nine" : "9",  
}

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
    sum = 0
    
    for line in data:
        matches = re.findall(r"\d", line)
        
        if len(matches) > 0:
            calibration = matches[0] + matches[-1]
            sum += int(calibration)
    
    print("Part 1 Answer:", sum)
    
    ### Part 2
    sum = 0
    
    for line in data:
        # ?=() captures without consuming, allowing overlapping matches to both be found
        # | ... | format allows the multiline formatted expression to work
        matches = re.findall(r"""(?=(\d))|
                                 |(?=(one))|
                                 |(?=(two))|
                                 |(?=(three))|
                                 |(?=(four))|
                                 |(?=(five))|
                                 |(?=(six))|
                                 |(?=(seven))|
                                 |(?=(eight))|
                                 |(?=(nine))""", line)
        
        # Extract Captures
        for i in range(0, len(matches)):
            for j in range(0, len(matches[i])):
                if matches[i][j] != '':
                    if matches[i][j] in NUM_MAP:
                        matches[i] = NUM_MAP[matches[i][j]]
                    else:
                        matches[i] = matches[i][j]
                    
                    break
                
        calibration = matches[0] + matches[-1]
        sum += int(calibration)
        
    print("Part 2 Answer:", sum)
    
    print("End")

if __name__ == "__main__":
    main()