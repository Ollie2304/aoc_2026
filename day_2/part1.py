with open("input.txt", "r") as file:
    program = file.read().strip()

waypoints = ['r','o','y','g','b','v']

current_pos = 0
distance = 0
total_distance = 0

for instruction in program:
    target_pos = waypoints.index(instruction)
    distance = (target_pos - current_pos) % 6 or 6
    total_distance += distance
    current_pos = target_pos

print(total_distance)
