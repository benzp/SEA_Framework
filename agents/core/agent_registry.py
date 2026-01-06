from agents.intent_job_match.job_discovery_agents import job_discovery_agent
from agents.intent_job_match.job_matching_agents import job_matching_agent
from agents.intent_job_match.formatting_agent import formatting_agent

AGENT_REGISTRY = {
    "JobDiscoveryAgent": job_discovery_agent,
    "JobMatchingAgent": job_matching_agent,
    "JobListFormattingAgent":formatting_agent
}



 