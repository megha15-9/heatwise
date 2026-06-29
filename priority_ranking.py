def calculate_priority(heat_score, population_density):
    priority_score = (heat_score * 0.7 + population_density * 0.3)
    return round(priority_score, 2)