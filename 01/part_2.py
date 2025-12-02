initial_position = 50
zero_counting = 0

with open("input.txt", "r") as file:
    sequence_rotations = file.read()

rotations = sequence_rotations.strip().split('\n')

for line in rotations:
    rotation = line[0]
    distance = int(line[1:])
    
    if rotation == 'L':
        for i in range(1, distance + 1):
            if (initial_position - i) % 100 == 0:
                zero_counting += 1
        initial_position = (initial_position - distance) % 100
    else:
        for i in range(1, distance + 1):
            if (initial_position + i) % 100 == 0:
                zero_counting += 1
        initial_position = (initial_position + distance) % 100

print(zero_counting)