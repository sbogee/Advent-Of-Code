dictionary = {}
current = []


def get_current_directory():
    directory = dictionary
    for directory_name in current:
        directory = directory[directory_name]
    return directory

def change_directory(command):
    directory_name = command.split()[-1]
    if directory_name == "..":
        current.pop()
    else:
        directory = get_current_directory()
        directory[directory_name] = {}
        current.append(directory_name)

def compute_dir_sizes(node: dict, path: str = "", sizes: dict[str, int] | None = None) -> dict[str, int]:
    if sizes is None:
        sizes = {}

    total = 0

    for key, value in node.items():
        if key == "files":
            for entry in value:
                size_str = entry.split(" ", 1)[0]
                total += int(size_str)
        elif isinstance(value, dict):
            child_path = "/" if path == "" and key == "/" else f"{path.rstrip('/')}/{key}"
            compute_dir_sizes(value, child_path, sizes)
            total += sizes[child_path]

    current_path = path if path else "/"
    sizes[current_path] = total
    return sizes

with open('input.txt', 'r') as file:
    for line in file: 
        line = line.strip()

        if line.startswith("$ cd"):
            change_directory(line)

        elif line.startswith("$ ls"):
            directory = get_current_directory()
            directory["files"] = []
            line = file.readline().strip()
            while not line.startswith("$ cd"):
                if not line.startswith("dir"):
                    if line not in directory["files"]:
                        directory["files"].append(line)
                line = file.readline().strip()
                if line == "":
                    break

            if line.startswith("$ cd"):
                change_directory(line)

sizes = compute_dir_sizes(dictionary)

# TASK PART 1
result = 0
for _, total_size in sizes.items():
    if total_size <= 100000:
        result += total_size
print(result)

# TASK PART 2
sorted_by_sizes = sorted(sizes.items(), key=lambda item: item[1])
memory_used = sorted_by_sizes[-1][1]
unused_place = 70000000 - memory_used
memory_to_delete = 30000000 - unused_place

for _, total_size in sorted_by_sizes:
    if total_size >= memory_to_delete:
        print(total_size)
        break

