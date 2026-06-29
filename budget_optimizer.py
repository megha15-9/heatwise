interventions = {
    "Trees": {
        "cost": 500,
        "cooling": 0.00001
    },
    "Cool Roofs": {
        "cost": 20000,
        "cooling": 0.002
    },
    "Green Corridor": {
        "cost": 1000000,
        "cooling": 0.1
    }
}


def optimize_budget(budget, ndvi, building_density, road_density):
    """
    Dynamically allocate budget based on urban characteristics.
    building_density and road_density should be 0-1 fractions.
    """
    if ndvi < 0.2:
        tree_percent = 0.7
        roof_percent = 0.2
        corridor_percent = 0.1

    elif building_density > 0.8:
        tree_percent = 0.2
        roof_percent = 0.6
        corridor_percent = 0.2

    elif road_density > 0.8:
        tree_percent = 0.3
        roof_percent = 0.3
        corridor_percent = 0.4

    else:
        tree_percent = 0.4
        roof_percent = 0.4
        corridor_percent = 0.2

    tree_budget = budget * tree_percent
    roof_budget = budget * roof_percent
    corridor_budget = budget * corridor_percent

    result = {}

    result["Trees"] = int(tree_budget / interventions["Trees"]["cost"])
    result["Cool Roofs"] = int(roof_budget / interventions["Cool Roofs"]["cost"])
    result["Green Corridor"] = int(corridor_budget / interventions["Green Corridor"]["cost"])

    return result


def calculate_cooling(plan):
    cooling = 0
    cooling += plan["Trees"] * interventions["Trees"]["cooling"]
    cooling += plan["Cool Roofs"] * interventions["Cool Roofs"]["cooling"]
    cooling += plan["Green Corridor"] * interventions["Green Corridor"]["cooling"]
    return round(cooling, 2)
