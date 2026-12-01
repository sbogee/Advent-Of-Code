points_1 = 0
points_2 = 0

with open('input.txt', 'r') as file:
    for line in file:
        opponent, response = line.split()
        opponent = "ABC".index(opponent)
        response = "XYZ".index(response)

        # TASK PART 1
        points_1 += response + 1 + ((response - opponent + 1) % 3) * 3

        # TASK PART 2
        shape = (opponent + response - 1) % 3
        points_2 += shape + 1 + response * 3

print(points_1)
print(points_2)