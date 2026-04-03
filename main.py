from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="RenewCred Verification Fee API",
    description="Flat pricing verification fee calculator",
    version="1.0"
)

# ------------------------------------------------
# Pricing Configuration (Flat Pricing)
# ------------------------------------------------
pricing_config = {
    "EV Fleets": 90,
    "Solar Energy": 45,
    "Biochar (Industrial)": 900,
    "Biochar (Artisanal)": 450,
    "Compressed Biogas (CBG)": 135,
    "Clean Cookstove": 90,
    "Livestock Methane": 180
}

# ------------------------------------------------
# Request Model
# ------------------------------------------------
class CalculationRequest(BaseModel):
    methodology: str
    expected_year: float

# ------------------------------------------------
# Root Endpoint
# ------------------------------------------------
@app.get("/")
def home():
    return {
        "message": "RenewCred Verification Fee API is running",
        "available_methodologies": list(pricing_config.keys())
    }

# ------------------------------------------------
# Calculation Endpoint
# ------------------------------------------------
@app.post("/calculate")
def calculate_fee(request: CalculationRequest):
    
    if request.methodology not in pricing_config:
        raise HTTPException(status_code=400, detail="Invalid methodology")

    if request.expected_year < 0:
        raise HTTPException(status_code=400, detail="Tonnes cannot be negative")

    price_per_tonne = pricing_config[request.methodology]
    total_fee = request.expected_year * price_per_tonne

    return {
        "methodology": request.methodology,
        "price_per_tonne": price_per_tonne,
        "expected_tonnes": request.expected_year,
        "total_fee": total_fee
    }

# ------------------------------------------------
# Optional: Pricing Table Endpoint
# ------------------------------------------------
@app.get("/pricing")
def get_pricing():
    return pricing_config
