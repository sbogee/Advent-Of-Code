sum_of_calories = {}

i = 0
with open('input.txt', 'r') as file:
    for line in file: 
        line = line.strip()
        if not line:
            i += 1
        else:
            cal = int(line)
            sum_of_calories[i] = sum_of_calories.get(i, 0) + cal

# TASK PART 1
result = max(sum_of_calories.values())
print(result)

# TASK PART 2
max_3 = sorted(sum_of_calories.values(), reverse=True)[:3]
result = sum(max_3)
print(result)