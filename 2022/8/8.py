import math

def is_tree_visible(grid, x, y):
    height = grid[x][y]
    column = [row[y] for row in grid]
    directions = (
        grid[x][:y],
        grid[x][y + 1:],
        column[:x],
        column[x + 1:],
    )

    return any(
        all(tree < height for tree in direction)
        for direction in directions
    )

def calc_scenic_score(grid, x, y):
    height = grid[x][y]
    column = [row[y] for row in grid]
    directions = (
        grid[x][:y][::-1],
        grid[x][y + 1:],
        column[:x][::-1],
        column[x + 1:],
    )

    return math.prod([
        next((i + 1 for i, tree in enumerate(direction) if tree >= height), len(direction))
        for direction in directions
    ])

with open("input.txt", "r") as f:
    grid = [[int(ch) for ch in line.strip()] for line in f if line.strip()]

visible = len(grid) * 2 + (len(grid[0]) - 2) * 2
max_scenic_score = 0

for i in range(1, len(grid)-1):
    for j in range(1, len(grid[i])-1):
        # TASK PART 1
        if is_tree_visible(grid, i, j):
            visible += 1

        # TASK PART 2
        if calc_scenic_score(grid, i, j) > max_scenic_score:
            max_scenic_score = calc_scenic_score(grid, i, j)

print(visible)
print(max_scenic_score)