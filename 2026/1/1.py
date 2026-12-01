import math

count_of_id = {}

with open('input.txt', 'r') as file:
    for line in file: 
        id = int(line.strip())
        count_of_id[id] = count_of_id.get(id, 0) + 1

# TASK PART 1
max_3 = sorted(count_of_id, key=count_of_id.get, reverse=True)[0:3]
result = math.prod(max_3)

print(result)

# TASK PART 2
min_3 = sorted(count_of_id, key=count_of_id.get)[0:3]
result = math.prod(min_3)

print(result)