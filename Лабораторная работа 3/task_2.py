def find_common_participants(first_group, second_group, separator=","):
    if not first_group or not second_group:
        return []

    first_participants = first_group.split(separator)
    second_participants = second_group.split(separator)

    common_participants = set(first_participants).intersection(second_participants)
    result = list(common_participants)
    result.sort()
    return result
