def calculate_reduction(trees, cool_roofs, green_corridor):
    reduction = 0
    reduction += trees * 0.00001
    reduction += cool_roofs * 0.002
    reduction += green_corridor * 0.1
    return round(reduction, 2)


def simulate(current_temp, trees, cool_roofs, green_corridor):
    reduction = calculate_reduction(trees, cool_roofs, green_corridor)
    new_temp = round(current_temp - reduction, 2)
    return new_temp, reduction


def simulate_heat_score(current_score, reduction):
    new_score = current_score - (reduction * 5)
    if new_score < 0:
        new_score = 0
    return round(new_score, 2)