file_path = '/Users/ddempsey/Code/advent-of-code/Day2/input.txt'

with open(file_path, 'r') as file:
    for line in file:
        data = line.strip().split(',')

all_ids = []

for item in data:
    split = item.split('-')
    a = split[0]
    b = split[1]
    product_ids = list(range(int(a), int(b)+1))
    all_ids.append(product_ids)

final = 0

def repeats(s):
    n = len(s)
    for x in range(1, n // 2 + 1):
        substring = s[:x]
        if substring * (n // x) == s:
            return True
    return False

for i in all_ids:
    for j in i:
        if j == 1010:
            pass
        temp = str(j)
        if repeats(temp):
            print("Invalid ID found: " + temp)
            final += j

        # if len(temp) % 2 == 0:
        #     n = len(temp) // 2
        #     a = temp[:n]
        #     b = temp[n:]
        #     if a == b:
        #         final += j

print(final)

