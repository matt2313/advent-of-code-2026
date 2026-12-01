from common.fileparse import get_input_file_as_ints


def main():
        list_of_ids = get_input_file_as_ints()
        sorted_counts_of_ids = [(k,v) for k,v in sorted(count_ids(list_of_ids).items(), key=lambda x: x[1])]

        part_1_answer = sorted_counts_of_ids[-3][0] * sorted_counts_of_ids[-2][0] * sorted_counts_of_ids[-1][0]
        part_2_answer = sorted_counts_of_ids[0][0] * sorted_counts_of_ids[1][0] * sorted_counts_of_ids[2][0]

        print(f"Part 1: {part_1_answer}")
        print(f"Part 2: {part_2_answer}")


def count_ids(list_of_ids):
    count_of_ids = dict()
    for this_id in list_of_ids:
        if this_id in count_of_ids:
            count_of_ids[this_id] += 1
        else:
            count_of_ids[this_id] = 1
    return count_of_ids


if __name__ == "__main__":
    main()
