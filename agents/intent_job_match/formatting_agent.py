from crewai import Agent, Task
from agents.tools.word_document_generator import word_document_generator
import json
import os

# Define the Formatting Agent
formatting_agent = Agent(
    role="Formatting Agent",
    goal=(
        "Format job listings into a structured format with Word document generation. "
        "Create both display text and downloadable Word document with professional formatting."
    ),
    backstory=(
        "You are an expert at formatting job listings for readability and professional presentation. "
        "You take matched job data and format it with clear structure, numbered headings, and proper spacing. "
        "You generate both on-screen display text and a Word document that users can download for future reference."
    ),
    tools=[word_document_generator],
    verbose=True
)

# Define the Formatting Task
formatting_task = Task(
    description=(
        "You are a Formatting Agent.\n\n"
        "You will receive matched jobs data from the previous stage.\n"
        "The matched_jobs data is stored in the shared context.\n\n"
        "STUDENT REQUEST:\n"
        "{student_request}\n\n"
        "MATCHED JOBS DATA:\n"
        "{matched_jobs}\n\n"
        "INSTRUCTIONS:\n"
        "1. Extract the matched_jobs data from the context above. It should be a JSON array (either as a string or already parsed).\n"
        "2. If matched_jobs is a string, parse it as JSON. If it's already a list/array, use it directly.\n"
        "3. Parse the JSON to get a list of job objects.\n"
        "3. For each job, extract and use the following fields:\n"
        "   - title (role name)\n"
        "   - company (company name)\n"
        "   - location\n"
        "   - site (job portal)\n"
        "   - job_url\n"
        "   - matching_score (percentage 0-100, may be number or string)\n"
        "   - matching_rationale\n"
        "   - job_description (full description)\n"
        "   - role_summary (1-3 sentences - generate from job_description if not present)\n\n"
        "4. First, generate the formatted text display:\n"
        "   For each job (numbered starting from 1), format as follows:\n"
        "   \n"
        "   <Number>.<Role Name> - <Company Name>\n"
        "   Role Summary: <1-3 sentences>\n"
        "   Location: <location>\n"
        "   Job Portal: <portal>\n"
        "   Additional Details: <job_url>\n"
        "   Matching Score: <score>%\n"
        "   Matching Rationale: <rationale>\n"
        "   \n"
        "   Add a blank line between each job listing.\n\n"
        "5. Then, generate the Word document:\n"
        "   - Call the word_document_generator tool with the JSON array of jobs\n"
        "   - The tool will create a Word document with proper formatting\n"
        "   - Save the document path returned by the tool\n\n"
        "6. Your final output must be a valid JSON object with exactly these fields:\n"
        "   {\n"
        '     "formatted_text": "<the complete formatted text with all jobs>",\n'
        '     "document_path": "<the file path returned from word_document_generator tool>"\n'
        "   }\n\n"
        "CRITICAL REQUIREMENTS:\n"
        "- Job numbering must start from 1 and increment sequentially\n"
        "- If role_summary is missing, extract first 1-3 sentences from job_description\n"
        "- Format matching_score as a percentage (e.g., 85%)\n"
        "- Use paragraph breaks (blank lines) between jobs, NOT page breaks\n"
        "- Ensure all required fields are included for each job\n"
        "- The formatted_text should be ready for display on screen\n"
        "- The document_path should be the exact path returned by the tool"
    ),
    agent=formatting_agent,
    expected_output=(
        "A valid JSON object with exactly two fields: 'formatted_text' (string containing all formatted job listings "
        "with numbered headers, role summaries, location, portal, URL, score, and rationale, separated by paragraph breaks) "
        "and 'document_path' (string path to the generated Word document file)."
    )
)

