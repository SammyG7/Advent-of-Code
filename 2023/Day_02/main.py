import os
import re

import pandas as pd

INPUT_FILE = "input.txt"
# INPUT_FILE = "test_input.txt"

BLUE = 14
RED = 12
GREEN = 13

def parse_game(game, allowed_blue, allowed_red, allowed_green):
    game = game.split(":")
    game_id = game[0]
    sets = game[1]
    
    sets = sets.split(";")
    max_blue = -1
    max_red = -1
    max_green = -1
    
    for set in sets:
        num_blue, num_red, num_green = parse_set(set) 
        
        if num_blue > max_blue:
            max_blue = num_blue
            
        if num_red > max_red:
            max_red = num_red
        
        if num_green > max_green:
            max_green = num_green
    
    sum = 0
    if (max_blue <= allowed_blue) and (max_red <= allowed_red) and (max_green <= allowed_green):
        sum = int(re.search(r"\d+", game_id).group(0))
    
    return sum

def min_game(game):
    game = game.split(":")
    sets = game[1]
    
    sets = sets.split(";")
    max_blue = 0
    max_red = 0
    max_green = 0
    
    for set in sets:
        num_blue, num_red, num_green = parse_set(set) 
        
        if num_blue > max_blue:
            max_blue = num_blue
            
        if num_red > max_red:
            max_red = num_red
        
        if num_green > max_green:
            max_green = num_green
    
    return max_blue*max_green*max_red

def parse_set(set):
    num_blue = 0
    num_red = 0 
    num_green = 0
    
    set = set.split(",")
    
    for pull in set:
        num_balls = int(re.search(r"\d+", pull).group(0))
        
        if "blue" in pull:
            num_blue = num_balls
        elif "red" in pull:
            num_red = num_balls
        elif "green" in pull:
            num_green = num_balls
    
    return num_blue, num_red, num_green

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
    for game in data:
        sum += parse_game(game, BLUE, RED, GREEN)
        
    print("Part 1 Answer:", sum)
    
    ### Part 2
    sum = 0
    for game in data:
        sum += min_game(game)
        
    print("Part 2 Answer:", sum)
    
    print("End")

if __name__ == "__main__":
    main()