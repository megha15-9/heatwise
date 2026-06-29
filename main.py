from heat_score import calculate_heat_score, get_risk_level
from recommendation_engine import recommend
from budget_optimizer import optimize_budget, calculate_cooling
from simulator import simulate
ndvi = 0.15
building_density = 0.80
road_density = 0.70
water_distance = 4

budget = 50000000
current_temp = 44
heat_score = calculate_heat_score(
    ndvi,
    building_density,
    road_density
)

risk = get_risk_level(heat_score)

print("\n=== HEAT ANALYSIS ===")
print("Heat Score:", heat_score)
print("Risk Level:", risk)
recommendations = recommend(
    ndvi,
    building_density,
    road_density,
    water_distance
)

print("\n=== RECOMMENDATIONS ===")

for r in recommendations:
    print("✓", r)
plan = optimize_budget(budget)

print("\n=== BUDGET PLAN ===")

print("Trees:", plan["Trees"])
print("Cool Roofs:", plan["Cool Roofs"])
print("Green Corridor:", plan["Green Corridor"])

cooling = calculate_cooling(plan)

print("\nExpected Cooling:", cooling, "°C")

new_temp, reduction = simulate(
    current_temp,
    plan["Trees"],
    plan["Cool Roofs"],
    plan["Green Corridor"]
)

print("\n=== SIMULATION ===")

print("Before:", current_temp, "°C")
print("After :", new_temp, "°C")
print("Reduction:", reduction, "°C")