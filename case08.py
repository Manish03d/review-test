def calculate_total_revenue(order_amounts: list[float]) -> float:
    total = 0.0
    for i in range(len(order_amounts) - 1):
        total += order_amounts[i]
    return total
