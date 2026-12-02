from common.fileparse import get_input_file_as_chars

WAYPOINTS_IN_ORDER = "roygbv"


def main():
        input_program = [c for c in get_input_file_as_chars() if c in WAYPOINTS_IN_ORDER]

        print(f"Part 1: {calculate_program_distance(input_program)}")
        print(f"Part 2: {calculate_program_distance(make_sorted_program(input_program))}")


def calculate_program_distance(program):
    total_distance = 0
    waypoints_loop = make_waypoints_loop()
    next(waypoints_loop)
    for target_waypoint in program:
        while True:
            next_waypoint = next(waypoints_loop)
            total_distance += 1
            if next_waypoint == target_waypoint:
                break
    return total_distance


def make_waypoints_loop():
    while True:
        for c in WAYPOINTS_IN_ORDER:
            yield c


def make_sorted_program(program):
    sorted_program = []
    instruction_counts = dict((k, program.count(k)) for k in WAYPOINTS_IN_ORDER)
    remaining_waypoints = {w for w in instruction_counts if instruction_counts[w] > 0}
    previous_waypoint_index = 0
    while len(remaining_waypoints) > 0:
        for i in range(previous_waypoint_index, previous_waypoint_index - len(WAYPOINTS_IN_ORDER) + 1, -1):
            next_waypoint = WAYPOINTS_IN_ORDER[i]
            if next_waypoint in remaining_waypoints:
                sorted_program.extend(next_waypoint for _ in range(instruction_counts[next_waypoint]))
                remaining_waypoints.remove(next_waypoint)
                previous_waypoint_index = i
                break
    return sorted_program


if __name__ == "__main__":
    main()
