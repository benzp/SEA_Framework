from agents.intent_job_match.job_discovery_agents import job_discovery_task
from agents.intent_job_match.job_matching_agents import job_matching_task
from agents.intent_job_match.formatting_agent import formatting_task

TASK_REGISTRY = {
    "JobDiscoveryTask": job_discovery_task,
    "JobMatchingTask": job_matching_task,
    "JobListFormattingTask":formatting_task

}

   

