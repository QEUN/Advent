with open("rotations.txt") as f:
    rotations = [str(line.strip()) for line in f]

counter = 0

def rotate(value, command):
    dirrection = command[0]
    steps = int(command[1:]) 

    if dirrection == 'L':
        return (value - steps) % 100
    elif dirrection == 'R':
        return (value + steps) % 100
    else:
        raise ValueError("Invalid command")


pos = 0

for vars in rotations:
    pos = rotate(pos, vars)

    if pos == 0:
        counter += 1

print(counter)