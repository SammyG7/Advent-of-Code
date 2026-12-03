import os
import re

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_2.txt"

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    data = ""
    with open(file_path, 'r') as file:
        data = file.read()
        
    matches = re.findall(r"mul\((\d*),(\d*)\)", data)
    
    sum = 0
    for pair in matches:
        sum += int(pair[0])*int(pair[1])
        
    print("Part 1 Answer:", sum)

    matches = re.findall(r"mul\((\d*),(\d*)\)|(do\(\))|(don't\(\))", data)
    
    sum = 0
    enabled = True
    for pair in matches:
        if pair[3] != '':
            enabled = False
        elif pair[2] != '':
            enabled = True
        elif enabled:
            sum += int(pair[0])*int(pair[1])
            
    print("Part 2 Answer:", sum)
    
    print("End")

if __name__ == "__main__":
    main()