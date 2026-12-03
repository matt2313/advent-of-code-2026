from common.fileparse import get_input_file_as_chars


def main():
    tree_locations = get_tree_locations(get_input_file_as_chars())

    num_squares = count_squares(tree_locations)
    print(f"Part 1: {num_squares}")

    num_squares_with_diagonals = count_squares(tree_locations, True)
    print(f"Part 2: {num_squares_with_diagonals}")


def get_tree_locations(input_chars):
    tree_locations = set()
    row_num = 0
    col_num = 0
    for c in input_chars:
        if c == '\n':
            row_num += 1
            col_num = 0
            continue
        if c == '#':
            tree_locations.add((col_num, row_num))
        col_num += 1
    return tree_locations


def count_squares(tree_locations, include_diagonals=False):
    num_squares = 0
    max_col = max(c for (c, _) in tree_locations)
    max_row = max(r for (_, r) in tree_locations)

    for row in range(max_row + 1):
        for col in range(max_col + 1):
            for square_size in range(1, min(max_col - col + 1, max_row - row + 1)):
                is_square = ((col, row) in tree_locations
                             and (col + square_size, row) in tree_locations
                             and (col, row + square_size) in tree_locations
                             and (col + square_size, row + square_size) in tree_locations)
                if is_square:
                    num_squares += 1
                    # print(f"S({col},{row}) ({col + square_size},{row}) ({col},{row + square_size}) ({col + square_size},{row + square_size})")

                # Part 2
                if include_diagonals:
                    for rotation_offset in range(1, square_size):
                        is_square = (    (col + rotation_offset, row) in tree_locations
                                     and (col + square_size, row + rotation_offset) in tree_locations
                                     and (col, row + square_size - rotation_offset) in tree_locations
                                     and (col + square_size - rotation_offset, row + square_size) in tree_locations)
                        if is_square:
                            num_squares += 1
                            """
                            print(f"D({col + rotation_offset},{row}) "
                                  f"({col + square_size + square_size},{row + rotation_offset}) "
                                  f"({col},{row + square_size - rotation_offset}) "
                                  f"({col + square_size - rotation_offset},{row + square_size})")
                            """
    return num_squares


if __name__ == "__main__":
    main()
