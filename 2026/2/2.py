from collections import Counter

with open('input.txt', 'r') as file:
    instruction = file.readline().strip()

# TASK PART 1
idx = 0
current = 'r'
colors = "roygbv"
position = {color: i for i, color in enumerate(colors)}

for color in instruction:
    step = (position[color] - position[current]) % len(colors)
    idx += step or len(colors) 
    current = color

print(idx)

# TASK PART 2
char_count = dict(Counter(instruction))
colors = "rvbgyo"
current = 'r'
steps = 0
for i in colors:
    i_count = char_count.get(i, 0)
    if i_count != 0:
        steps += (char_count[i] - 1) * 6
        tmp = (position[i] - position[current]) % len(colors)
        steps += tmp or len(colors) 
        current = i

print(steps)