with open("input.txt") as file:
    data = file.read().strip()
    data = data.split("\n")


def count_square(grid):
    nb_square = 0
    for id_row, row in enumerate(grid):
        for x_pos, x_value in enumerate(row):
            if x_value == "#":
                x_2nd_tree = x_pos
                for pos_to_check in row[x_pos + 1 :]:
                    x_2nd_tree += 1
                    if pos_to_check == "#":
                        distance = x_2nd_tree - x_pos
                        try:
                            if (grid[id_row + distance][x_pos] == "#") and (
                                grid[id_row + distance][x_2nd_tree] == "#"
                            ):
                                nb_square += 1
                        except IndexError:
                            pass
    return nb_square


print(count_square(data))
