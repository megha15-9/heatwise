def recommend(ndvi, building_density, road_density, water_distance):
    """
    Generate recommendations based on urban parameters.
    building_density and road_density: 0-1 fractions
    water_distance: kilometers
    """
    recommendations = []

    if ndvi < 0.2:
        recommendations.append("Plant Trees")

    if building_density > 0.7:
        recommendations.append("Cool Roofs")

    if road_density > 0.7:
        recommendations.append("Reflective Pavements")

    if water_distance > 2:
        recommendations.append("Water Body Restoration")

    # Always give at least one recommendation
    if not recommendations:
        recommendations.append("Plant Trees")

    return recommendations