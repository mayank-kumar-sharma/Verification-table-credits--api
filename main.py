from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="RenewCred Verification Fee API",
    description="Flat pricing verification fee calculator for carbon credit methodologies",
    version="1.1"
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
# Request Model (UPDATED)
# ------------------------------------------------
class CalculationRequest(BaseModel):
    methodology: str = Field(
        ...,
        example="Solar Energy",
        description="Selected carbon credit methodology"
    )
    expected_credits: float = Field(
        ...,
        example=50000,
        description="Expected carbon credits issuance (in tonnes)"
    )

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

    if request.expected_credits < 0:
        raise HTTPException(status_code=400, detail="Credits cannot be negative")

    price_per_tonne = pricing_config[request.methodology]
    total_fee = request.expected_credits * price_per_tonne

    return {
        "methodology": request.methodology,
        "price_per_tonne": price_per_tonne,
        "expected_credits": request.expected_credits,
        "total_fee": total_fee,
        "currency": "INR",
        "unit": "per tonne"
    }

# ------------------------------------------------
# Pricing Table Endpoint
# ------------------------------------------------
@app.get("/pricing")
def get_pricing():
    return {
        "currency": "INR",
        "unit": "per tonne",
        "pricing": pricing_config
    }
