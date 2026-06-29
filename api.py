from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware


from heat_score import calculate_heat_score, get_risk_level
from recommendation_engine import recommend
from budget_optimizer import optimize_budget, calculate_cooling
from simulator import simulate
from priority_ranking import calculate_priority

app = FastAPI(title="HeatWise AI API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CORS — allow the Vite dev server (localhost:5173) and any origin for hackathon demo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "project": "HeatWise AI",
        "status": "Running",
        "version": "1.0.0",
        "endpoints": ["/analyze", "/budget", "/simulate", "/priority", "/full-analysis"]
    }


@app.get("/analyze")
def analyze(
    ndvi: float = Query(..., description="Vegetation index (0-1)"),
    building_density: float = Query(..., description="Building density fraction (0-1)"),
    road_density: float = Query(..., description="Road density fraction (0-1)"),
    water_distance: float = Query(..., description="Distance to water in km"),
):
    heat_score = calculate_heat_score(ndvi, building_density, road_density)
    risk = get_risk_level(heat_score)
    recommendations = recommend(ndvi, building_density, road_density, water_distance)

    return {
        "heat_score": heat_score,
        "risk_level": risk,
        "recommendations": recommendations
    }


@app.get("/budget")
def budget_plan(
    budget: int = Query(..., description="Total budget in rupees/currency"),
    ndvi: float = Query(...),
    building_density: float = Query(...),
    road_density: float = Query(...),
):
    plan = optimize_budget(budget, ndvi, building_density, road_density)
    cooling = calculate_cooling(plan)

    return {
        "budget": budget,
        "recommended_plan": plan,
        "expected_cooling": cooling
    }


@app.get("/simulate")
def run_simulation(
    current_temp: float = Query(..., description="Current temperature in Celsius"),
    trees: int = Query(...),
    cool_roofs: int = Query(...),
    green_corridor: int = Query(...),
):
    new_temp, reduction = simulate(current_temp, trees, cool_roofs, green_corridor)

    return {
        "before_temperature": current_temp,
        "after_temperature": new_temp,
        "temperature_reduction": reduction
    }


@app.get("/priority")
def priority_rank(
    heat_score: float = Query(...),
    population_density: float = Query(..., description="Population density (0-100)"),
):
    score = calculate_priority(heat_score, population_density)

    return {
        "heat_score": heat_score,
        "population_density": population_density,
        "priority_score": score
    }


@app.get("/full-analysis")
def full_analysis(
    ndvi: float = Query(..., description="Vegetation index (0-1)"),
    building_density: float = Query(..., description="Building density fraction (0-1)"),
    road_density: float = Query(..., description="Road density fraction (0-1)"),
    water_distance: float = Query(..., description="Distance to nearest water body in km"),
    budget: int = Query(..., description="Total mitigation budget"),
    current_temp: float = Query(..., description="Current ambient temperature in Celsius"),
):
    # 1. Heat analysis
    heat_score = calculate_heat_score(ndvi, building_density, road_density)
    risk = get_risk_level(heat_score)

    # 2. Priority score (use building density as proxy for population density)
    population_density_proxy = building_density * 100
    priority_score = calculate_priority(heat_score, population_density_proxy)

    # 3. Recommendations
    recommendations = recommend(ndvi, building_density, road_density, water_distance)

    # 4. Budget optimization
    plan = optimize_budget(budget, ndvi, building_density, road_density)

    # 5. Expected cooling from budget plan
    cooling = calculate_cooling(plan)

    # 6. Temperature simulation
    new_temp, reduction = simulate(
        current_temp,
        plan["Trees"],
        plan["Cool Roofs"],
        plan["Green Corridor"]
    )

    return {
        "heat_score": heat_score,
        "risk_level": risk,
        "priority_score": round(priority_score, 2),
        "expected_cooling": cooling,
        "recommendations": recommendations,
        "budget_plan": {
            "Trees": plan["Trees"],
            "Cool Roofs": plan["Cool Roofs"],
            "Green Corridor": plan["Green Corridor"]
        },
        "simulation": {
            "before_temperature": current_temp,
            "after_temperature": new_temp,
            "temperature_reduction": reduction
        }
    }
print("🔥 Frontend connected successfully!")