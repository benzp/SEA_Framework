from crewai import Agent, Task, Crew, Process
import json

INTENT_REGISTRY = {
    "JOB_DISCOVERY_AND_MATCHING": "Find jobs matching a student profile",
    "RESUME_OPTIMIZATION": "Improve or tailor a resume",
    "INTERVIEW_PREPARATION": "Prepare for interviews",
    "UNKNOWN_INTENT": "Intent cannot be confidently determined"
}


intent_identifier_agent = Agent(
    role="Intent Identifier",
    goal="Identify the user's intent from a fixed intent registry",
    backstory=(
        "You are a control-plane agent. "
        "You only classify intent. "
        "If unsure, return UNKNOWN_INTENT."
    ),
    verbose=True
)

intent_identifier_task = Task(
    description=(
        "You will be given:\n"
        "1. A student request: {student_request}\n"
        "2. A list of supported intents with descriptions {supported_intents} \n\n"
        "INSTRUCTIONS:\n"
        "- Select EXACTLY ONE intent_id from the supported intents\n"
        "- If confidence < 0.6, return intent_id as UNKNOWN_INTENT\n"
        "- Do NOT invent new intent IDs\n\n"
        "OUTPUT FORMAT (JSON ONLY):\n"
        "{\n"
        '  "intent_id": "<INTENT_ID>",\n'
        '  "confidence": <float between 0 and 1>,\n'
        '  "rationale": "<short explanation>"\n'
        "}"
    ),
    agent=intent_identifier_agent,
    expected_output=(
        "A valid JSON object containing exactly three fields: "
        "intent_id, confidence, and rationale."
        "OUTPUT FORMAT (JSON ONLY):\n"
        "{\n"
        '  "intent_id": "<INTENT_ID>",\n'
        '  "confidence": <float between 0 and 1>,\n'
        '  "rationale": "<short explanation>"\n'
        "}"
    )
)

def run_intent_identifier(student_request: str) -> str:
    crew = Crew(
        agents=[intent_identifier_agent],
        tasks=[intent_identifier_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff(
        inputs={
                "student_request": student_request,
                "supported_intents": INTENT_REGISTRY
                }
    )

    try:
        parsed = json.loads(str(result))
    except Exception:
        return "UNKNOWN_INTENT"

    if parsed["intent_id"] not in INTENT_REGISTRY:
        parsed["intent_id"] = "UNKNOWN_INTENT"
        parsed["confidence"] = 0.0

    return parsed["intent_id"]
