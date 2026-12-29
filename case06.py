def calculate_average(scores: list[float]) -> float:
    total = 0.0
    for score in scores:
        total += score
    return total / len(scores)
