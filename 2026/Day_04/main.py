import os

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"
# INPUT_FILE = "test_input_2.txt"

WILDCARD = "?"
DEFAULT_VAL = "x"

def overlay_substrings(pattern: str) -> int:
    valid_length = len(pattern)

    # Loop through all possible lengths of substrings
    for substr_len in range(1, len(pattern)):
        substrings = [pattern[i:i+substr_len] for i in range(0, len(pattern), substr_len)]

        # Create trailing characters if string can't be divided neatly
        substrings[-1] += "?"*(len(substrings[0]) - len(substrings[-1]))

        # Overlay all of the substrings with each other, checking for any mismatched values
        substrings_valid = True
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

        if substrings_valid:
            valid_length = substr_len
            break

    return valid_length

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
        total_length += overlay_substrings(pattern)

    print("Part 1 Answer:", total_length)
    
    ### Part 2
    pattern = "".join(data)
    total_length = overlay_substrings(pattern)

    print("Part 2 Answer:", total_length)
    
    print("End")

if __name__ == "__main__":
    main()