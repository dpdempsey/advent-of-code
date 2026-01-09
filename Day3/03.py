file_path = "/Users/ddempsey/Code/advent-of-code/Day3/input.txt"

with open(file_path, 'r') as file:
    lines = file.readlines()
lines = [[int(char) for char in line.strip()] for line in lines]

def make_two_digit_string(a, b):
    _a = str(a)
    _b = str(b)
    str_two_digit = _a + _b
    return int(str_two_digit)
def convert_list_of_ints(nums):
    result = ''
    for i in range(0, len(nums)):
        result += str(nums[i])
    
    return int(result)

result = 0
a = 0
b = 0

def part_one():
    for battery in lines:
        print("Battery is: " + str(battery))
        possible_jolts = []
        a = 0
        b = 0
        for i in range(0, len(battery)-1):
            a = battery[i]
            j = i+1
            b = max(battery[j:])

            max_jolt = make_two_digit_string(a,b)
            print("Max jolt for battery is: " + str(max_jolt))
            possible_jolts.append(max_jolt)
        print("All posisble max jolts: " + str(possible_jolts))
        print("Max jolt for this batter is: "+ str(max(possible_jolts)))
        print()
        result += max(possible_jolts)

for battery in lines:
    stack = []
    for i in range(0, len(battery)):
        remaining = len(battery[i:])
        while stack and stack[-1] < battery[i] and len(stack) + remaining > 12:
            stack.pop()
        if len(stack) < 12:
            stack.append(battery[i])
    max_12 = convert_list_of_ints(stack)
    print("Max jolt is: " + str(max_12))
    result += max_12
    print()

print("Total result is: " + str(result))
