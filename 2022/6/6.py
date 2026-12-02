def find_message_marker(message, length):
    for i in range(0, len(message)-length):
        if len(set(message[i:i+length])) == len(message[i:i+length]):
            print(i + length)
            break

with open('input.txt', 'r') as file:
    datastream = file.readline().strip()

# TASK PART 1
find_message_marker(datastream, 4)

# TASK PART 2
find_message_marker(datastream, 14)