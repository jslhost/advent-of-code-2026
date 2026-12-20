def travel_distance(positions, pattern):
    position, distances_sum = 0, 0
    for value in positions:
        distance = (value - position - 1) % len(pattern) + 1
        position = value
        distances_sum += distance
    return distances_sum


with open("input.txt") as file:
    data = file.read().rstrip()

pattern = "roygbv"
position_values = [pattern.index(letter) for letter in data]
position_values_rearranged = sorted(
    [value if value > 0 else len(pattern) for value in position_values], reverse=True
)

print(
    travel_distance(position_values, pattern),
    travel_distance(position_values_rearranged, pattern),
)
