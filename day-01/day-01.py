with open("input.txt") as file:
    data = [int(line) for line in file]

frequency_id = {}
for item_id in data:
    frequency_id[item_id] = frequency_id.get(item_id, 0) + 1

top3_largest = sorted(frequency_id, key=frequency_id.get)[-3:]

top3_product = 1
for item_id in top3_largest:
    top3_product *= item_id

print(top3_product)

# part 2

top3_smallest = sorted(frequency_id, key=frequency_id.get)[:3]
top3_product = 1
for item_id in top3_smallest:
    top3_product *= item_id
print(top3_product)
