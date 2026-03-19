from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API is running"}

@app.get("/analyze/{sector}")
def analyze_sector(sector: str):

    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector name")

    report = f"""
# Market Analysis Report: {sector.capitalize()}

## Overview
The {sector} sector in India is growing steadily.

## Trends
- Increasing demand
- Government support
- Rising investments

## Opportunities
- Expansion into new markets
- Export potential

## Risks
- Competition
- Regulations
"""

    return {"report": report}