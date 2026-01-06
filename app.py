
from fastapi import FastAPI
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
        raise ValueError("OPENAI_API_KEY not set")
app = FastAPI()
from agents.core.intent_identifier import run_intent_identifier
from agents.core.execution_planner import run_execution_plan_creator
from agents.core.execution_manager import run_execution_plan

class SEARequest(BaseModel):
    student_request: str
    student_profile: str

class SEAResponse(BaseModel):
    intent: str
    result: str


from crewai import Crew, Process

@app.post("/sea/execute", response_model=SEAResponse)
def run_sea(req: SEARequest):

    # Step 1: Identify intent

    intent = run_intent_identifier(req.student_request)
    print ("Intent = ", intent)

    execution_plan = run_execution_plan_creator(intent)

    print("Execution Plan: ", json.dumps(execution_plan, indent=2))

    # Step 3: Shared context
    shared_context = {
        "student_request": req.student_request,
        "student_profile": req.student_profile
    }

    # Step 4: Execute plan
    result = run_execution_plan(execution_plan, shared_context)

    print("Final Result ***************************:", result, "******************************")

    return SEAResponse(
        intent=intent,
        result=str(result)
    )


