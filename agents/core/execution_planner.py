from crewai import Agent, Task, Crew, Process
import json

# EXECUTION_PLAN_REGISTRY = {
#     "JOB_DISCOVERY_AND_MATCHING": {
#         "workflow_id": "JOB_DISCOVERY_AND_MATCHING",
#         "stages": [
#             {
#                 "stage_id": "job_collection",
#                 "stage_type": "execution",
#                 "tasks": [
#                     {"task_id": "linkedin_search", "agent": "LinkedInJobSearchAgent"},
#                     {"task_id": "naukri_search", "agent": "NaukriJobSearchAgent"},
#                     {"task_id": "monster_search", "agent": "MonsterJobSearchAgent"}
#                 ],
#                 "output_key": "raw_jobs"
#             },
#             {
#                 "stage_id": "job_data_validation",
#                 "stage_type": "control",
#                 "tasks": [
#                     {"task_id": "validate_job_data", "agent": "JobDataValidatorAgent"}
#                 ]
#             },
#             {
#                 "stage_id": "job_matching",
#                 "stage_type": "execution",
#                 "tasks": [
#                     {"task_id": "match_jobs", "agent": "JobMatchingAgent"}
#                 ],
#                 "input_keys": ["raw_jobs", "student_profile"],
#                 "output_key": "job_matches"
#             },
#             {
#                 "stage_id": "match_confidence_validation",
#                 "stage_type": "control",
#                 "tasks": [
#                     {"task_id": "validate_match_confidence", "agent": "MatchConfidenceValidatorAgent"}
#                 ]
#             }
#         ]
#     }
# }


EXECUTION_PLAN_REGISTRY = {
    "JOB_DISCOVERY_AND_MATCHING": {
    "workflow_id": "JOB_DISCOVERY_AND_MATCHING",
    "stages": [
        {
            "stage_id": "job_collection_and_matching",
            "stage_type": "execution",
            "tasks": [
                {"task_id": "JobDiscoveryTask", "agent_id": "JobDiscoveryAgent"},
                {"task_id": "JobMatchingTask", "agent_id": "JobMatchingAgent"}
            ],
            "output_key": "matched_jobs"
        },
        {
            "stage_id": "job_formatting",
            "stage_type": "execution",
            "tasks": [
                {"task_id": "JobListFormattingTask", "agent_id": "JobListFormattingAgent"}
            ],
            "output_key": "formatted_output"
        }
    ]
}
}


execution_planner = Agent(
    role="Execution Plan Creator",
    goal="Select and return the correct stage-based execution plan for a given intent",
    backstory=(
        "You are a planning-plane agent. "
        "You do not execute tasks. "
        "You do not invent workflows. "
        "You only select a plan from the provided registry."
    ),
    verbose=True
)


# sea/planner.py (continued)

planner_task = Task(
    description=(
        "You will be given:\n\n"
        "INTENT ID:\n"
        "{intent_id}\n\n"
        "AVAILABLE EXECUTION PLANS:\n"
        "{execution_plan_registry}\n\n"
        "INSTRUCTIONS:\n"
        "- Select the execution plan that EXACTLY matches the given intent_id\n"
        "- Do NOT modify the plan structure\n"
        "- Do NOT invent new stages or tasks\n"
        "- If no plan exists for the intent_id, return null\n\n"
        "OUTPUT FORMAT (JSON ONLY):\n"
        "{\n"
        '  "workflow_id": "<INTENT_ID>",\n'
        '  "stages": [ ... ]\n'
        "}"
    ),
    agent=execution_planner,
    expected_output="A valid JSON execution plan containing workflow_id and stages"
)

def run_execution_plan_creator(intent_id: str) -> dict:
    crew = Crew(
        agents=[execution_planner],
        tasks=[planner_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff(
        inputs={
            "intent_id": intent_id,
            "execution_plan_registry": EXECUTION_PLAN_REGISTRY
        }
    )

    try:
        plan = json.loads(str(result))
    except Exception:
        raise ValueError("Execution Plan Creator returned invalid JSON")

    # Hard guardrail
    if plan.get("workflow_id") != intent_id:
        raise ValueError("Returned execution plan does not match intent")

    return plan