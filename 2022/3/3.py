def get_priority(c):
    if c.isupper():
        return ord(c) - 38
    else:
        return ord(c) - 96

sum_of_priorities_1 = 0
sum_of_priorities_2 = 0

group = []

with open('input.txt', 'r') as file:
    for line in file:
        l = line.strip()

        # TASK PART 1
        first = l[:len(l) // 2]
        second = l[len(l) // 2 :]

        common_items = set(first) & set(second)
        badge = next(iter(common_items))
        sum_of_priorities_1 += get_priority(badge)

        # TASK PART 2
        group.append(l)
        if len(group) == 3:
            common_items = set(group[0]) & set(group[1]) & set(group[2])
            badge = next(iter(common_items))
            sum_of_priorities_2 += get_priority(badge)
            group = []


print(sum_of_priorities_1)
print(sum_of_priorities_2)