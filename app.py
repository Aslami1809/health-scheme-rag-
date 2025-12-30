# app.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # ← ADD THIS
from pydantic import BaseModel
from rag_engine import query_rag

app = FastAPI(title="Health Scheme Eligibility Checker")

# ← ADD CORS MIDDLEWARE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all domains (ok for public API)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RequestModel(BaseModel):
    name: str
    age: int
    gender: str
    operation: str
    amount_in_rupees: int

@app.post("/query")
def check_eligibility(request: RequestModel):
    try:
        q = f"Name: {request.name}, Age: {request.age}, Procedure: {request.operation}, Cost: ₹{request.amount_in_rupees:,}"
        return {"summary": query_rag(q)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))