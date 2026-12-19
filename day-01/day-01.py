def ids_product(ids):
    product = 1
    for item_id in ids:
        product *= item_id
    return product


with open("input.txt") as file:
    data = [int(line) for line in file]


frequency_id = {}
for item_id in data:
    frequency_id[item_id] = frequency_id.get(item_id, 0) + 1

sorted_ids = sorted(frequency_id, key=frequency_id.get)


print(ids_product(sorted_ids[-3:]), ids_product(sorted_ids[:3]))
