from crewai import Agent, Task

# Define the Job Matching Agent
job_matching_agent = Agent(
    role="Job Matching Agent",
    goal=(
        "Match job descriptions with the student's profile and rank them based on matching scores."
    ),
    backstory=(
        "You analyze job descriptions provided by the Job Discovery Agent and match them with the student's profile. "
        "Your goal is to identify the best job fits based on skills and qualifications, ranking them by the percentage match."
    ),
    tools=[],  # You can add specific tools if required in the future
    verbose=True
)

# Define the Job Matching Task
job_matching_task = Task(
    description=(
        "You are a Job Matching Agent.\n\n"
        "STUDENT PROFILE:\n"
        "{student_profile}\n\n"
        "INSTRUCTIONS:\n"
        "- Match the job description of each jobs with the student's profile based on skills and qualifications.\n"
        "- Calculate a matching score for each job based on how well it fits the student's skills.\n"
        "- Provide rationale for the matching score.\n"
        "- Return ONLY the top 10 matched jobs.\n"
        "OUTPUT REQUIREMENTS:\n"
        "- Return a JSON array of the top 10 matched jobs.\n"
        "- Each job must include the existing information obtained via job search such as title, company, location, site, job_description, job_url."
        "- Additionally, include matching_score and matching rationale fields for each job."
        "- matching_score should be a percentage value between 0-100."
        "- matching_rationale should be a brief explanation (1-2 sentences) of why the job was matched."
        "- Sort the jobs in descending order based on matching_score."
    ),
    agent=job_matching_agent,
    expected_output=(
        "A JSON array of the top 10 matched jobs with "
        "title, company, location, site, job_description, job_url, matching_score, and matching_rationale."
    )
)
