def calculate_heat_score(ndvi, building_density, road_density):
    score = 0
    score += (1 - ndvi) * 40        # Less vegetation = more heat
    score += building_density * 35  # More buildings = more heat
    score += road_density * 25      # More roads = more heat
    return round(score, 2)


def get_risk_level(score):
    if score >= 70:
        return "High Risk"
    elif score >= 40:
        return "Medium Risk"
    else:
        return "Low Risk"