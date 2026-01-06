from crewai import Task
from agents.execution_manager import execution_manager

human_approval_task = Task(
    description=(
        "Present the matched jobs to the student and wait for approval. "
        "Respond with APPROVED or REJECTED."
    ),
    expected_output="APPROVED or REJECTED",
    agent=execution_manager,  # manager mediates human input
)

def get_human_decision():
    decision = input("\nApprove recommendations? (yes/no): ").strip().lower()
    return "APPROVED" if decision == "yes" else "REJECTED"

