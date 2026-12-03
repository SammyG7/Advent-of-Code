import os
import re

import pandas as pd

# INPUT_FILE = "input.txt"
INPUT_FILE = "test_input.txt"

def process_rules(rules: str) -> dict[list]:
    rule_dict = {}
    
    for rule in rules:
        rule = rule.split("|")
        rule_key = rule[0]
        rule_val = rule[1]
        
        if rule_key not in rule_dict:
            rule_dict[rule_key] = []
            
        rule_dict[rule_key].append(rule_val)
    
    return rule_dict

def check_updates(rules, updates) -> list[str]:
    middle_values = []
    incorrect_updates = []
    
    for update in updates:
        middle_value = check_update(rules, update)
        
        if middle_value == -1:
            incorrect_updates.append(update)
        else:
            middle_values.append(middle_value)
    
    return middle_values, incorrect_updates

def check_update(rules, update):
    if type(update) == str:
        update = update.split(",")
    
    for i in range(1, len(update)):
        cur_val = update[i]
        prev_vals = update[0:i]
        
        for prev_val in prev_vals:
            if cur_val not in rules:
                continue
            
            if prev_val in rules[cur_val]:
                return -1
    
    return update[len(update)//2]

def sum_strings(strings):
    sum = 0
    
    for val in strings:
        sum += (int)(val)
        
    return sum

def reorder_updates(rules, updates):
    fixed_updates = []
    
    for update in updates:
        fixed_updates.append(reorder_update(rules, update.split(","), 1))
    
    return fixed_updates

def reorder_update(rules, update, index):
    if index == len(update):
        return update 
    
    for i in range(index, len(update)):
        cur_val = update[i]
        
        if cur_val not in rules:
            continue
        
        correct_vals = []
        wrong_vals = []
        for j in range(0, i):
            prev_val = update[j]
            
            if prev_val in rules[cur_val]:
                wrong_vals.append(prev_val)
            else:
                correct_vals.append(prev_val)
                
            update = correct_vals + [cur_val] + wrong_vals + update[i+1:]
            update = reorder_update(rules, update, len(correct_vals + [cur_val]) + 1)
    
    return update
    
def main():
    print("Start")
    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(dir_path, INPUT_FILE)
    
    ### Read Data
    ## Read Into List
    rules = []
    updates = []
    with open(file_path, 'r') as file:
        for line in file:
            if line == '\n':
                break
            
            rules.append(line.rstrip())
            
        for line in file:
            updates.append(line.rstrip())
    
    ### Part 1
    rules = process_rules(rules)
    middle_values, incorrect_updates = check_updates(rules, updates)
    sum = sum_strings(middle_values)
    
    print("Part 1 Answer:", sum)
    
    ### Part 2
    fixed_updates = reorder_updates(rules, incorrect_updates)
    middle_values, incorrect_updates = check_updates(rules, fixed_updates)
    sum = sum_strings(middle_values)
    
    print("Part 2 Answer:", sum)
    
    print("End")

if __name__ == "__main__":
    main()