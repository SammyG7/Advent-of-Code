import os
import re

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

WILDCARD = "?"
DEFAULT_VAL = "x"

def validate_substring(full_string: str, substring: str) -> bool:
    substring_valid = True

    # Walk through strings to see if they match
    for i in range(len(full_string)):
        sub_i = i % len(substring)
        if full_string[i] != substring[sub_i]:
            substring_valid = False
            break

    return substring_valid

def find_minimum_sequence(pattern: str) -> int:
    minimum_length = len(pattern)

    # Check possible substrings
    for substr_len in range(1, len(pattern)):
        substr = pattern[:substr_len]

        if validate_substring(pattern, substr):
            minimum_length = substr_len
            break
        
    return minimum_length

def find_valid_substring(pattern: str) -> str:
    valid_substring = ""
    for substr_len in range(1, len(pattern)):
        substrings = [pattern[i:i+substr_len] for i in range(0, len(pattern), substr_len)]

        # Create trailing characters if string can't be divided neatly
        substrings[-1] += "?"*(len(substrings[0]) - len(substrings[-1]))

        # Check if all substring values match
        substrings_valid = True
        valid_substring = ""

        for i in range(substr_len):
            comparison_val = WILDCARD

            for substring in substrings:
                # If wildcard, continue
                if substring[i] == WILDCARD:
                    continue
                # If this is the first real value we've found, use it to compare others
                elif comparison_val == WILDCARD:
                    comparison_val = substring[i]
                # If neither are wildcards, check for mismatch
                elif substring[i] != comparison_val:
                    substrings_valid = False
                    break
            
            if not substrings_valid:
                break
            elif comparison_val == WILDCARD:
                valid_substring += DEFAULT_VAL
            else:
                valid_substring += comparison_val

        if substrings_valid:
            break

    # If we couldn't find a valid substring, then the shortest must be the full string
    if valid_substring == "":
        valid_substring = pattern

    return valid_substring

def fill_wildcards(pattern: str) -> str:
    # Guard for the edge case where the whole strings is wild
    if pattern.replace("?", "") == "":
        return DEFAULT_VAL*len(pattern)
    
    # If there are any wildcards at the beginning or end, remove them and recurse
    middle_pattern_start = re.search(r"^\?*", pattern).span()[1]
    middle_pattern_end = re.search(r"\?*$", pattern).span()[0]
    full_pattern_len = len(pattern)

    if middle_pattern_start != 0 or middle_pattern_end != len(pattern):
        pattern = fill_wildcards(pattern[middle_pattern_start:middle_pattern_end])

    # Handle middle wildcards
    if WILDCARD in pattern:
        pattern = find_valid_substring(pattern)

    # Handle prefix/suffix wildcards
    i = -1
    for _ in range(middle_pattern_start, 0, -1):
        pattern = pattern[i] + pattern 
        i -= 1

    i = middle_pattern_start
    for _ in range(len(pattern), full_pattern_len):
        pattern = pattern + pattern[i]
        i += 1

    return pattern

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
    total_length = 0
    for pattern in data:
        if WILDCARD in pattern:
            pattern = fill_wildcards(pattern)

        total_length += find_minimum_sequence(pattern)

    print("Part 1 Answer:", total_length)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()