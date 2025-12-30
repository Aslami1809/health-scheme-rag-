# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_engine import query_rag
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="Health Scheme Eligibility API")

class EligibilityRequest(BaseModel):
    name: str
    age: int
    gender: str
    operation: str
    amount_in_rupees: int

@app.post("/query")
async def check_eligibility(request: EligibilityRequest):
    try:
        user_query = (
            f"Name: {request.name}, Age: {request.age}, Gender: {request.gender}, "
            f"Procedure: {request.operation}, Cost: ₹{request.amount_in_rupees:,}"
        )
        summary = query_rag(user_query)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Optional: for testing
@app.get("/")
def root():
    return {"message": "Health Scheme Eligibility API is running!"}