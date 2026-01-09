from collections import Counter

file_path = '/Users/ddempsey/Code/advent-of-code/Day5/input.txt'

with open(file_path, 'r') as file:
    lines = file.readlines()
lines = [line.strip() for line in lines]

def split_list_at_value(original_list, split_value):
    result = []
    current_sublist = []
    for item in original_list:
        if item == split_value:
            if current_sublist:  # Add the sublist only if it's not empty
                result.append(current_sublist)
            current_sublist = []  # Reset for the next sublist
        else:
            current_sublist.append(item)
    if current_sublist:  # Add any remaining elements as a sublist
        result.append(current_sublist)
    return result

def split_id_range(input):
    temp = []
    for id in input:
        split_str = id.split('-')
        temp.append((int(split_str[0]), int(split_str[-1])))
    return temp

split_lists = split_list_at_value(lines, '')
fresh_ids_str = split_lists[0]
ingredient_ids = split_lists[-1]
fresh_ids = split_id_range(fresh_ids_str)

def part_one(ingredient_ids, fresh_ids):
    results = set()
    for ing in ingredient_ids:
        for id_range in fresh_ids:
            if int(ing) in range(id_range[0], id_range[-1]+1):
                results.add(ing)
    
    return results

def merge_ranges(fresh_ids):
    fresh_ids.sort()
    #print(fresh_ids)
    result = {}
    i = 0

    current_range = fresh_ids[0]
    for i in range(1, len(fresh_ids)):
        if fresh_ids[i][0] > current_range[1]:
            result[current_range] = current_range[1] - current_range[0] + 1
            current_range = fresh_ids[i]
        else:
            current_range = (current_range[0], max(current_range[1],fresh_ids[i][1]))
    
    result[current_range] = current_range[1] - current_range[0] + 1
    return sum(result.values())

    # while i < len(fresh_ids)-1:
    #     if fresh_ids[i][1] < fresh_ids[i+1][0]:
    #         result[fresh_ids[i]] = fresh_ids[i][1] - fresh_ids[i][0] + 1
    #         i += 1
    #     else:
    #         for j in range(i, len(fresh_ids)-1):
    #             if fresh_ids[i][1] < fresh_ids[j+1][0]:
    #                 merged = (fresh_ids[i][0], fresh_ids[j+1][1])
    #                 result[merged] = merged[1] - merged[0] + 1
    #                 i = j + 1
    #                 break
    #         i += 1
    # print(result)

merged_ranges = merge_ranges(fresh_ids)

print(merged_ranges)

def part_two(fresh_ids):
    for id_range in fresh_ids:
        pass
    return result

result = part_one(ingredient_ids, fresh_ids)
#result_2 = part_two(fresh_ids)

#print(len(result_2))

