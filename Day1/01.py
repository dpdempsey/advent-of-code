import math
file_path = "/Users/ddempsey/Code/advent-of-code/Day1/input2.txt"

with open(file_path, 'r') as file:
    lines = file.readlines()
lines = [line.strip() for line in lines]

result = 0
start = 50

for item in lines:
    direction = item[:1]
    value = int(item[1:])
    # result += value // 100
    # offset = value % 100

    # if offset != 0:
    #     if direction == "L":
    #         offset = -offset
    #     posn = start + offset

    #     if start != 0 and (posn <= 0 or posn >= 100):
    #         result += 1
    #     start = posn % 100

    result += value // 100
    offset = value % 100

    if direction == 'L':
        offset = -offset
    posn = start + offset

    if start != 0 and (posn <= 0 or posn >= 100):
        result += 1
    start = posn % 100


print("\nfinal result is: " + str(result))
