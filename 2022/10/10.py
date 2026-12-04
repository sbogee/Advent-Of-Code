x = 1
cycle = 1
strength = 0
crt = []
tmp_crt = ""

with open('input.txt', 'r') as file:
    for line in file: 
        line = line.strip()

        if line == "noop":
            duration = 1
            value = 0
        else:
            duration = 2
            value = int(line.split()[1])

        for _ in range(duration):
            # TASK PART 1
            if cycle % 40 == 20:
                strength += cycle * x

            # TASK PART 2
            if (cycle - (cycle // 40 * 40)) - 1 in [x - 1, x, x + 1]:
                tmp_crt += "#"
            else:
                tmp_crt += "."

            if cycle % 40 == 0:
                crt.append(tmp_crt)
                tmp_crt = ""

            cycle += 1

        x += value

print(strength)

for i in crt:
    print(i)

