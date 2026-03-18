from fastapi import FastAPI
from ai import get_ai_response

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/test")
def test():
    return {"message": "API is working"}
@app.get("/analyze/{sector}")
def analyze(sector: str):
    prompt = f"Give market analysis for {sector} sector in India with trends, opportunities and risks"
    
    result = get_ai_response(prompt)
    
    return {
        "sector": sector,
        "analysis": result
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)