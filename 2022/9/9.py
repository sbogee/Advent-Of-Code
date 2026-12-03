moves = {'U': (-1, 0),
         'D': (1, 0),
         'L': (0, -1),
         'R': (0, 1)}

head = [0, 0]
tail = [0, 0]
locs_1 = {(0, 0)}

rope = [[0, 0] for _ in range(10)]
locs_2 = {(0, 0)}

with open('input.txt', 'r') as file:
    for line in file:
        d, s = line.strip().split()
        s = int(s)
        x, y = moves[d]

        for _ in range(s):
            # TASK PART 1
            head[0] += x
            head[1] += y

            dx_1 = head[0] - tail[0]
            dy_1 = head[1] - tail[1]

            if max(abs(dx_1), abs(dy_1)) > 1:
                tail[0] += (dx_1 > 0) - (dx_1 < 0) 
                tail[1] += (dy_1 > 0) - (dy_1 < 0) 

            locs_1.add(tuple(tail))

            # TASK PART 2
            rope[0][0] += x
            rope[0][1] += y

            for i in range(1, 10):
                dx_2 = rope[i-1][0] - rope[i][0]
                dy_2 = rope[i-1][1] - rope[i][1]

                if max(abs(dx_2), abs(dy_2)) > 1:
                    rope[i][0] += (dx_2 > 0) - (dx_2 < 0) 
                    rope[i][1] += (dy_2 > 0) - (dy_2 < 0) 

            locs_2.add(tuple(rope[-1]))

print(len(locs_1))
print(len(locs_2))





