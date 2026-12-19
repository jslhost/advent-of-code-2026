with open("input.txt") as file:
    data = [int(line) for line in file]

frequency_id = {}
for item_id in data:
    frequency_id[item_id] = frequency_id.get(item_id, 0) + 1

top3 = sorted(frequency_id, key=frequency_id.get)[-3:]

top3_product = 1
for item_id in top3:
    top3_product *= item_id

print(top3_product)
