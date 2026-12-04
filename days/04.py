from common.fileparse import get_input_file_as_chars
from itertools import cycle

VALID_BARCODE_CHARS = "roygbv"


def main():
    input_string = get_input_file_as_chars()

    barcodes = "".join(input_string).split("\n")
    total_command_count = sum(len(generate_command_list_recursively(b)) for b in barcodes)
    # Replace this with part 2's solution if you don't want it to take ages
    # total_command_count = sum(len(generate_command_list_efficiently(b)) for b in barcodes)
    print(f"Part 1: {total_command_count}")

    input_as_single_barcode = "".join(filter(lambda x: x != '\n', input_string))
    print(f"Part 2: {len(generate_command_list_efficiently(input_as_single_barcode))}")


def validate_command_for_barcode(command, barcode):
    if len(command) < 1:
        return False
    command_cycle = cycle(command)
    for next_char in barcode:
        next_command = next(command_cycle)
        if next_char == '?':
            continue
        if next_command == '?':
            continue
        if next_char == next_command:
            continue
        return False
    return True


def generate_command_list_recursively(barcode, barcode_prefix="", command_prefix=""):
    if len(barcode) < 1:
        return command_prefix
    if validate_command_for_barcode(command_prefix, barcode_prefix + barcode):
        return command_prefix

    next_char = barcode[0]
    remaining_barcode = barcode[1:]
    if next_char in VALID_BARCODE_CHARS:
        return generate_command_list_recursively(remaining_barcode, barcode_prefix + next_char, command_prefix + next_char)
    elif next_char == '?':
        potential_command_lists = list(filter(lambda x: x is not None, [generate_command_list_recursively(
            remaining_barcode, barcode_prefix + next_char, command_prefix + c) for c in VALID_BARCODE_CHARS]))
        if len(potential_command_lists) < 1:
            return None
        else:
            return min(potential_command_lists, key=lambda x: len(x))
    else:
        raise Exception(f"'{next_char}' is not a valid barcode character")


def generate_command_list_efficiently(barcode):
    for command_length in range(1, len(barcode) + 1):
        potential_commands = [""]
        for command_char_index in range(command_length):
            next_char = barcode[command_char_index]
            if next_char in VALID_BARCODE_CHARS:
                potential_commands = [command + next_char for command in potential_commands]
            elif next_char == '?':
                any_character_is_valid = True
                for i in range(command_char_index, len(barcode), command_length):
                    if barcode[i] != '?':
                        any_character_is_valid = False
                        break
                if any_character_is_valid:
                    potential_commands = [command + '?' for command in potential_commands]
                else:
                    new_potential_commands = []
                    for potential_character in VALID_BARCODE_CHARS:
                        potential_character_is_valid = True
                        for i in range(command_char_index, len(barcode), command_length):
                            if barcode[i] not in [potential_character, '?']:
                                potential_character_is_valid = False
                                break
                        if potential_character_is_valid:
                            new_potential_commands.extend([command + potential_character for command in potential_commands])
                    potential_commands = new_potential_commands
            else:
                raise Exception(f"Invalid character '{next_char}' found in barcode")
        for command in potential_commands:
            if validate_command_for_barcode(command, barcode):
                return command
    raise Exception(f"No valid command could be found for barcode '{barcode}'")


if __name__ == "__main__":
    main()
