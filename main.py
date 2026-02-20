from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
import requests
import time
import math
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data
with open("data.json") as f:
    data = json.load(f)

# Metrics
metrics = {
    "inquiries": 0,
    "response_times": [],
    "conversions": 0,
    "revenue": 0,
    "time_saved": 0
}

class ChatRequest(BaseModel):
    question: str

class CapacityRequest(BaseModel):
    venue: str
    guests: int

class PriceRequest(BaseModel):
    venue: str
    guests: int
    addons: list[str] = []
    is_weekend: bool = False
    early_booking: bool = False

class OptimizeRequest(BaseModel):
    budget: float
    guests: int
    event_type: str

@app.get("/")
async def root():
    return {"message": "Venue Information Bot API"}

@app.post("/chat")
async def chat(request: ChatRequest):
    context = json.dumps(data)
    # Compress with ScaleDown
    scaledown_url = "https://api.scaledown.ai/compress"  # Assuming endpoint
    headers = {"Authorization": f"Bearer {os.getenv('SCALEDOWN_API_KEY')}"}
    payload = {"text": context + " " + request.question}
    try:
        response = requests.post(scaledown_url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        compressed = response.json().get("compressed", context)
    except:
        compressed = context  # Fallback

    # Send to Ollama
    ollama_url = os.getenv("OLLAMA_BASE_URL") + "/api/generate"
    prompt = f"Based on this venue data: {compressed}\nAnswer the question: {request.question}"
    ollama_payload = {"model": "gemma3:270m", "prompt": prompt, "stream": False}
    start_time = time.time()
    try:
        ollama_response = requests.post(ollama_url, json=ollama_payload, timeout=30)
        ollama_response.raise_for_status()
        answer = ollama_response.json()["response"]
    except:
        answer = "Sorry, I couldn't generate a response at this time."
    response_time = time.time() - start_time
    metrics["inquiries"] += 1
    metrics["response_times"].append(response_time)
    return {"response": answer}

@app.post("/calculate-capacity")
async def calculate_capacity(request: CapacityRequest):
    venue = next((v for v in data["venues"] if v["name"] == request.venue), None)
    if not venue:
        raise HTTPException(status_code=404, detail="Venue not found")
    sqft_per_person = data["sqft_per_person"]
    capacity = math.floor(venue["sqft"] / sqft_per_person)
    utilization = (request.guests / capacity) * 100 if capacity > 0 else 0
    warning = "Over capacity! Consider a larger venue." if utilization > 100 else "Safe capacity."
    return {
        "recommended_hall": venue["name"],
        "capacity": capacity,
        "utilization_percent": round(utilization, 2),
        "safety_warning": warning
    }

@app.post("/estimate-price")
async def estimate_price(request: PriceRequest):
    venue = next((v for v in data["venues"] if v["name"] == request.venue), None)
    if not venue:
        raise HTTPException(status_code=404, detail="Venue not found")
    base = venue["base_price"]
    catering = venue["catering_per_plate"] * request.guests
    addons_cost = sum(venue["av_addons"].get(addon, 0) for addon in request.addons)
    multiplier = 1
    if request.is_weekend:
        multiplier *= venue["multipliers"]["weekend"]
    # Assuming peak_season not specified, skip or add logic
    discount = 0
    if request.early_booking:
        discount += venue["discounts"]["early_booking"]
    if request.guests > 200:  # Bulk
        discount += venue["discounts"].get("bulk_guests", 0)
    subtotal = (base + catering + addons_cost) * multiplier * (1 - discount)
    tax = subtotal * data["pricing_rules"]["tax_rate"]
    service = subtotal * data["pricing_rules"]["service_fee"]
    total = subtotal + tax + service
    return {
        "breakdown": {
            "base_hall_price": base,
            "catering": catering,
            "addons": addons_cost,
            "multipliers_applied": multiplier,
            "discounts_applied": discount,
            "subtotal": round(subtotal, 2),
            "tax": round(tax, 2),
            "service_fee": round(service, 2),
            "total": round(total, 2)
        }
    }

@app.post("/optimize-event")
async def optimize_event(request: OptimizeRequest):
    suitable_venues = []
    for venue in data["venues"]:
        capacity = math.floor(venue["sqft"] / data["sqft_per_person"])
        if capacity >= request.guests:
            # Estimate cost
            base = venue["base_price"]
            catering = venue["catering_per_plate"] * request.guests
            subtotal = base + catering
            # Assume some addons or multipliers
            total_est = subtotal * 1.1  # Rough
            if total_est <= request.budget:
                suitable_venues.append({"name": venue["name"], "estimated_cost": round(total_est, 2)})
    if not suitable_venues:
        suggestion = "No venues fit your budget and guest count. Consider reducing guests or increasing budget."
        probability = 0
    else:
        best = min(suitable_venues, key=lambda x: x["estimated_cost"])
        suggestion = f"Recommended: {best['name']} at ${best['estimated_cost']}. "
        if request.budget > best["estimated_cost"] * 1.5:
            suggestion += "Upsell: Add AV equipment or catering upgrades."
        probability = 80 if request.budget >= best["estimated_cost"] * 1.2 else 50
        suggestion += f"Booking probability: {probability}%."

    # Use Ollama for summary
    ollama_url = os.getenv("OLLAMA_BASE_URL") + "/api/generate"
    prompt = f"Summarize event optimization for {request.event_type} with budget ${request.budget}, {request.guests} guests. {suggestion}"
    ollama_payload = {"model": "gemma3:270m", "prompt": prompt, "stream": False}
    try:
        ollama_response = requests.post(ollama_url, json=ollama_payload, timeout=30)
        summary = ollama_response.json()["response"]
    except:
        summary = suggestion
    return {"summary": summary, "options": suitable_venues}

@app.get("/metrics")
async def get_metrics():
    inquiries = metrics["inquiries"]
    avg_response_time = sum(metrics["response_times"]) / len(metrics["response_times"]) if metrics["response_times"] else 0
    conversion_rate = (metrics["conversions"] / inquiries * 100) if inquiries > 0 else 0
    return {
        "total_inquiries": inquiries,
        "avg_response_time": round(avg_response_time, 2),
        "conversion_rate": round(conversion_rate, 2),
        "estimated_revenue": metrics["revenue"],
        "sales_time_saved": metrics["time_saved"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)