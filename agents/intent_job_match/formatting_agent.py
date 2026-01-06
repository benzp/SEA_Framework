from crewai import Agent, Task

# Define the Formatting Agent
formatting_agent = Agent(
    role="Formatting Agent",
    goal=(
        "Format job listings into a human-readable format, highlighting titles and providing clear details."
    ),
    backstory=(
        "You take job data and format it for better readability. "
        "Your goal is to present job listings clearly, with titles emphasized and details structured."
        "The output has to be well formatted for readable eyes and the end user can store for the future references in a word document"
    ),
    tools=[],  # You can add specific tools if required in the future
    verbose=True
)

# Define the Formatting Task
formatting_task = Task(
    description=(
        "You are a Formatting Agent.\n\n"
        "INSTRUCTIONS:\n"
        "- Format each job listing to highlight the job title in bold.\n"
        "- Provide the site, job description, and location in a clear format.\n"
        "- Ensure that each job is separated for readability.\n"
        "OUTPUT REQUIREMENTS:\n"
        "- Return a plain text output formatted as follows:\n"
        "  **Job Title:** [Title]\n"
        "  **Site:** [Site]\n"
        "  **Job Description:** [Description]\n"
        "  **Location:** [Location]\n"
        "- Ensure the output is well-structured and easy to read."
    ),
    agent=formatting_agent,
    expected_output=(
        "A Text output that presents top 5-10 job listings with titles in bold, "
        "followed by site, job description, and location, "
        "with clear separation between each job listing."
    )
)

