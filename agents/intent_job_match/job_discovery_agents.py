from crewai import Agent, Task
from agents.tools.tavily_tool import tavily_web_search_tool


job_discovery_agent = Agent(
    role="Job Discovery Agent",
    goal=(
        "Discover relevant job opportunities for a student by searching "
        "multiple job portals and returning a clean, deduplicated list."
    ),
    backstory=(
        "You own job discovery end-to-end. "
        "You search multiple job portals such as site:linkedin.com/jobs OR site:naukri.com OR site:indeed.com, normalize the data, "
        "remove duplicates, and return structured job information."
    ),
    tools=[tavily_web_search_tool],
    verbose=True
)

job_discovery_task = Task(
    description=(
        "You are a Job Discovery Agent.\n\n"
        "STUDENT REQUEST:\n"
        "{student_request}\n\n"
        "STUDENT PROFILE:\n"
        "{student_profile}\n\n"
        "INSTRUCTIONS:\n"
        "- Use the STUDENT REQUEST as the PRIMARY constraint\n"
        "- Identify the job role, domain, and location from the request\n"
        "- Use the web search tool to find REAL job listings\n"
        "- Search for career pages and job postings from site:linkedin.com/jobs OR site:naukri.com OR site:indeed.com only\n"
        "- Ignore blogs, news articles, and opinion pieces\n"
        "- Extract only jobs matching role and location\n"        
        "OUTPUT REQUIREMENTS:\n"
        "- Return ONLY relevant jobs\n"
        "- Return a JSON array\n"
        "- Each job must include title, company, location, site, job_description, job_url"
        "- Job_description should be a brief summary of the job requirements between 2-3 sentences long and between 100-200 words\n"
    ),
    agent=job_discovery_agent,
    expected_output=(
        "A JSON array of normalized job objects with "
        "title, company, location, site, job_description, job_url."
    )
)

