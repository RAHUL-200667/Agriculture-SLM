
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .parser import parse_farmer_query
from .answer_generator import generate_answer

app = FastAPI(title="Agriculture-SLM API")

# Allow React frontend to communicate with Python backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class FarmerRequest(BaseModel):
    question: str
    reference: str = ""


@app.get("/")
def home():
    return {
        "message": "Agriculture-SLM API is running!"
    }


@app.post("/api/ask")
def ask_farmer(request: FarmerRequest):

    question = request.question.strip()
    reference = request.reference.strip()

    if not question:
        return {
            "error": "Please enter a farmer question."
        }

    parsed_result = parse_farmer_query(question)

    answer_result = generate_answer(
        question,
        reference
    )

    return {
        "parsed": parsed_result,
        "response": answer_result
    }
