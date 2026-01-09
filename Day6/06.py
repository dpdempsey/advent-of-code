import numpy as np
import math

file_path = "/Users/ddempsey/Code/advent-of-code/Day6/input.txt"

with open(file_path, 'r') as file:
    lines = file.readlines()
rows = [(" ".join(row.strip().split())).split(" ") for row in lines]

transposed_rows = [list(row) for row in zip(*rows)]

def part_one(transposed_rows):
    result = []
    for eq in transposed_rows:
        row_result = 0
        temp = [int(num) for num in eq if num not in ["+", "*"]]
        if eq[-1] == '+':
            row_result = sum(temp)
            result.append(row_result)
        else:
            agg = 1
            for num in temp:
                agg *= int(num)
            result.append(agg)

    print(sum(result))

transposed_rows = [list(row) for row in zip(*lines) if len(set(row)) > 1]

def part_two(rows):
    l = 0
    r = 0
    result_nums = []
    num_size = 0
    while l < len(rows):
        r += 1
        while  r < len(rows) and rows[r][-1] == " ":
            r += 1
        num_size = r-l
        collect_nums = []
        symbol = rows[l][-1]

        for i in range(l, r):
            num = ""
            for j in range(0,len(rows[i])-1):
                if rows[i][j] != " ":
                    num += rows[i][j]
            collect_nums.append(int(num))
        final = 0
        if symbol == "+":
            final = sum(collect_nums)
        else:
            final = math.prod(collect_nums)
        
        result_nums.append(final)
        l = r
    
    return sum(result_nums)

result = part_two(transposed_rows)

print(result)
