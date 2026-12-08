import os

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

def find_password(base_str: str, pass_start: int, pass_length: int) -> str:
    append_length = 1
    index = 0

    # Password start is 1 indexed, normalize to 0 index
    pass_start -= 1

    while len(base_str) <= pass_start + pass_length:
        substr = base_str[index:index+append_length]
        base_str += substr[::-1]

        append_length += 1
        index += 1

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
    password = find_password(data[0][6:], int(data[1][16:]), int(data[2][17:]))
    print("Part 1 Answer:", password)
    
    ### Part 2
    print("Part 2 Answer:", 0)
    
    print("End")

if __name__ == "__main__":
    main()