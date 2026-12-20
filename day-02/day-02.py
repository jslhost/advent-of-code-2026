with open("input.txt") as file:
    data = file.read().rstrip()

pattern = "roygbv"
pattern_values = [pattern.index(letter) for letter in data]

position, distances_sum = 0, 0
for value in pattern_values:
    distance = (value - position - 1) % len(pattern)
    position = value
    distances_sum += distance + 1

print(distances_sum)
