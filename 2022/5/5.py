import re
from copy import deepcopy


def move_crates(stacks, count, from_stack, to_stack, reverse=False):
    crates_to_move = stacks[from_stack][-count:]
    if reverse:
        crates_to_move.reverse()
    stacks[to_stack].extend(crates_to_move)
    del stacks[from_stack][-count:]


def get_result(stacks):
    top_crates = [stacks[i][-1] for i in sorted(stacks)]
    return "".join(top_crates)


stacks_1 = {}
stacks_2 = None

with open('input.txt', 'r') as file:
    for line in file:
        if line.strip().startswith("["):
            crate_positions = [
                match.start()
                for match in re.finditer(r'\[', line[:-1])
            ]
            stack_numbers = [
                position // 4 + 1
                for position in crate_positions
            ]
            crate_names = [
                line[:-1][position + 1]
                for position in crate_positions
            ]

            for stack_number, crate_name in zip(stack_numbers, crate_names):
                stacks_1.setdefault(stack_number, []).insert(0, crate_name)

        elif line.startswith("move"):
            _, count, _, from_stack, _, to_stack = line.split()
            count = int(count)
            from_stack = int(from_stack)
            to_stack = int(to_stack)

            if stacks_2 is None:
                stacks_2 = deepcopy(stacks_1)

            # TASK PART 1
            move_crates(stacks_1, count, from_stack, to_stack, reverse=True)

            # TASK PART 2
            move_crates(stacks_2, count, from_stack, to_stack)

print(get_result(stacks_1))
print(get_result(stacks_2))