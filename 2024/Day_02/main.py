import os

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_na.txt"

def safety_walk(row: pd.Series):
    is_increasing = row[0] < row[1]
    
    for i in range(0, len(row) - 1):
        if (row[i+1] != -1) and (
                (row[i] < row[i+1]) != is_increasing or
                (abs(row[i] - row[i+1]) < 1) or
                (abs(row[i] - row[i+1]) > 3)):
            return 0
        
    return 1

def dampened_safety_walk(row: pd.Series):
    problem_index = -1
    is_increasing = row[0] < row[1]
    
    for i in range(0, len(row) - 1):
        if (row[i+1] != -1) and (
                (row[i] < row[i+1]) != is_increasing or
                (abs(row[i] - row[i+1]) < 1) or
                (abs(row[i] - row[i+1]) > 3)):
            problem_index = i
            break
    
    if problem_index == -1:
        return 1
    else:
        if i > 0:
            row_previous = row.drop(problem_index - 1)
        else:
            row_previous = row
        row_cur = row.drop(problem_index)
        row_next = row.drop(problem_index + 1)
        
        row_previous.reset_index(drop=True, inplace=True)
        row_cur.reset_index(drop=True, inplace=True)
        row_next.reset_index(drop=True, inplace=True)
        
        return safety_walk(row_previous) or safety_walk(row_cur) or safety_walk(row_next)

def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    data = pd.read_csv(file_path, sep=" ", header=None)
    
    data.fillna(-1, inplace=True)
    
    safety_results = data.apply(lambda row: safety_walk(row), axis=1)
    
    print("Part 1 Answer:", safety_results.sum())
    
    dampened_safety_results = data.apply(lambda row: dampened_safety_walk(row), axis=1)
    
    print("Part 2 Answer:", dampened_safety_results.sum())
    
    print("End")

if __name__ == "__main__":
    main()