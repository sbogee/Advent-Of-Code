import re

stacks = {}

with open('input.txt', 'r') as file:
    for line in file:
        if line.strip().startswith("["):
            tmp = [match.start() for match in re.finditer(r'\[', line[:-1])]
            idxs = [t // 4 + 1 for t in tmp]
            chars = [line[:-1][t + 1] for t in tmp]

            for i in range(len(idxs)):
                stacks.setdefault(idxs[i], []).append(chars[i])

        elif line.startswith("move"):
            count = line.strip().split(' ')[1]
            from_stack = line.strip().split(' ')[3]
            to_stack = line.strip().split(' ')[5]

            

print(stacks)
        