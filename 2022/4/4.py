count_1 = 0
count_2 = 0

with open('input.txt', 'r') as file:
    for line in file:
        ranges = [int(num) for num in line.strip().replace(',', '-').split('-')]

        # TASK PART 1
        if ((ranges[0] <= ranges[2] and ranges[1] >= ranges[3]) or
            (ranges[2] <= ranges[0] and ranges[3] >= ranges[1])):
            count_1 += 1

        # TASK PART 2
        if ((ranges[0] <= ranges[2] and ranges[1] >= ranges[2]) or
            (ranges[2] <= ranges[0] and ranges[3] >= ranges[0])):
            count_2 += 1
        
print(count_1)
print(count_2)

        

