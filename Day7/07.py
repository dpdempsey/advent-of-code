file_path = "/Users/ddempsey/Code/advent-of-code/Day7/input2.txt"

with open(file_path, 'r') as file:
    lines = file.readlines()
lines = [line.strip() for line in lines][::2]

SPLITTER = "^"

start = lines[0].find("S")

for i in range(1, len(lines)):
    

