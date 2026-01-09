
filename = '/Users/ddempsey/Code/advent-of-code/Day4/input.txt'
matrix = []
with open(filename, 'r') as file:
    for line in file:
        elements_str = line.strip()
        row = [e for e in elements_str if e]
        
        if row:
            matrix.append(row)

ROLL = '@'
LIMIT = 4

def solution():
    rolls = set()
    coordinates = [
        (-1,-1),
        (-1,0),
        (0,-1),
        (1,0),
        (0,1),
        (1,1),
        (1,-1),
        (-1,1)
    ]

    for y, row in enumerate(matrix):
        for x, bin in enumerate(row):
            if bin == ROLL:
                rolls.add((x,y))

    result = 0
    round = 0
    to_remove = set()
    while True:
        print("Round " + str(round))
        removed = False
        for x, y in rolls:
            count = 0
            for p1,p2 in coordinates:
                if (x + p1, y + p2) in rolls:
                    count += 1
                if count > 3:
                    break
            if count < 4:
                result += 1
                to_remove.add((x,y))
                removed = True
        
        if not removed:
            break
        
        for x,y in to_remove:
            rolls.remove((x,y))
        to_remove.clear()
        round += 1

    return result

result = solution()
print(result)