from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv
from typing import Optional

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
    formatted_text: Optional[str] = None
    document_url: Optional[str] = None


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

    # Extract formatted output and document path from result
    formatted_text = None
    document_url = None
    
    formatted_output = result.get("formatted_output")
    if formatted_output:
        try:
            # Try to parse as JSON if it's a string
            if isinstance(formatted_output, str):
                formatted_data = json.loads(formatted_output)
            else:
                formatted_data = formatted_output
            
            # Extract formatted_text and document_path
            if isinstance(formatted_data, dict):
                formatted_text = formatted_data.get("formatted_text")
                document_path = formatted_data.get("document_path")
                
                # Generate document URL if path exists
                if document_path:
                    # Extract filename from path
                    filename = os.path.basename(document_path)
                    document_url = f"/sea/download/{filename}"
        except (json.JSONDecodeError, AttributeError):
            # If parsing fails, use the raw output
            formatted_text = str(formatted_output)
    
    # Fallback to result if formatted_output not found
    if formatted_text is None:
        formatted_text = str(result.get("matched_jobs", result))

    return SEAResponse(
        intent=intent,
        result=str(result),
        formatted_text=formatted_text,
        document_url=document_url
    )


@app.get("/sea/download/{filename}")
def download_document(filename: str):
    """
    Download endpoint for generated Word documents.
    """
    from agents.tools.word_document_generator import DOCUMENTS_DIR
    
    filepath = os.path.join(DOCUMENTS_DIR, filename)
    
    if not os.path.exists(filepath):
        return JSONResponse(
            status_code=404,
            content={"error": "Document not found"}
        )
    
    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )


