def build_multipliers(count: int) -> list:
    multipliers = []
    for factor in range(count):
        multipliers.append(lambda value: value * factor)
    return multipliers
