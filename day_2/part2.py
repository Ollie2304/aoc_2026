from collections import Counter

with open("input.txt", "r") as file:
    program = file.read().strip()

def get_distance(color):
    target_pos = waypoints.index(color)
    return (target_pos - current_pos) % 6 or 6

waypoints = ['r','o','y','g','b','v']
counts = Counter(program)

current_pos = 0
total_distance = 0

for _ in range(len(program)):
    available = [color for color, count in counts.items() if count > 0 ]
    chosen_color = max(available, key=get_distance)
    total_distance += get_distance(chosen_color)
    current_pos = waypoints.index(chosen_color)
    counts[chosen_color] -= 1

print(total_distance)
