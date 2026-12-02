import argparse

def get_input_file_as_ints():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file_path")
    args = parser.parse_args()
    input_ints = [int(line) for line in open(args.input_file_path)]
    return input_ints


def get_input_file_as_chars():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file_path")
    args = parser.parse_args()
    input_chars = [c for line in open(args.input_file_path) for c in line]
    return input_chars
