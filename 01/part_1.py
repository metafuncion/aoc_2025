dial_initial_position = 50
zero_counting = 0

with open("input.txt", "r") as file:
    sequence_rotations = file.read()

rotations = sequence_rotations.strip().split('\n')

for line in rotations:
    rotation = line[0]
    distance = int(line[1:])
    
    if rotation == 'L':
        dial_initial_position = (dial_initial_position - distance) % 100
    else: 
        dial_initial_position = (dial_initial_position + distance) % 100
        
    if dial_initial_position == 0:
        zero_counting += 1
    
print(zero_counting)
    
    