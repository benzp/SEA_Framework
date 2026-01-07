from crewai.tools import tool
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import json
import os
import uuid
from datetime import datetime

# Directory to store generated documents
DOCUMENTS_DIR = "generated_documents"
os.makedirs(DOCUMENTS_DIR, exist_ok=True)

@tool("word_document_generator")
def word_document_generator(jobs_data: str) -> str:
    """
    Generate a Word document from job listings data.
    
    Args:
        jobs_data: JSON string containing array of job objects with fields:
                  title, company, location, site, job_url, matching_score, 
                  matching_rationale, job_description, role_summary
    
    Returns:
        Path to the generated Word document file
    """
    try:
        # Parse the jobs data
        if isinstance(jobs_data, str):
            jobs = json.loads(jobs_data)
        else:
            jobs = jobs_data
        
        if not isinstance(jobs, list):
            return f"Error: Expected list of jobs, got {type(jobs)}"
        
        # Create a new Document
        doc = Document()
        
        # Set default font
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)
        
        # Add title
        title = doc.add_heading('Matched Job Opportunities', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add generation date
        date_para = doc.add_paragraph(f'Generated on: {datetime.now().strftime("%B %d, %Y at %I:%M %p")}')
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        date_para_format = date_para.runs[0].font
        date_para_format.italic = True
        date_para_format.size = Pt(10)
        
        # Add spacing after title
        doc.add_paragraph()
        
        # Process each job
        for idx, job in enumerate(jobs, start=1):
            # Job Header - Heading 1 style
            job_header_text = f"{idx}. {job.get('title', 'N/A')} - {job.get('company', 'N/A')}"
            job_heading = doc.add_heading(job_header_text, level=1)
            job_heading_format = job_heading.runs[0].font
            job_heading_format.bold = True
            
            # Role Summary
            role_summary = job.get('role_summary', '')
            if role_summary:
                doc.add_paragraph(f"Role Summary: {role_summary}")
            else:
                # Generate role summary from job_description if not provided
                job_desc = job.get('job_description', '')
                if job_desc:
                    # Use first 1-3 sentences from job description
                    sentences = job_desc.split('.')
                    summary_sentences = sentences[:3] if len(sentences) >= 3 else sentences
                    role_summary = '. '.join(s.strip() for s in summary_sentences if s.strip()) + '.'
                    doc.add_paragraph(f"Role Summary: {role_summary}")
            
            # Location
            location = job.get('location', 'N/A')
            doc.add_paragraph(f"Location: {location}")
            
            # Job Portal
            job_portal = job.get('site', 'N/A')
            doc.add_paragraph(f"Job Portal: {job_portal}")
            
            # Additional Details (Job URL)
            job_url = job.get('job_url', 'N/A')
            if job_url and job_url != 'N/A':
                url_para = doc.add_paragraph(f"Additional Details: ")
                url_run = url_para.add_run(job_url)
                url_run.font.color.rgb = RGBColor(0, 0, 255)  # Blue color for link
                url_run.font.underline = True
            else:
                doc.add_paragraph(f"Additional Details: {job_url}")
            
            # Matching Score
            matching_score = job.get('matching_score', 'N/A')
            if isinstance(matching_score, (int, float)):
                doc.add_paragraph(f"Matching Score: {matching_score}%")
            else:
                doc.add_paragraph(f"Matching Score: {matching_score}")
            
            # Matching Rationale
            matching_rationale = job.get('matching_rationale', 'N/A')
            doc.add_paragraph(f"Matching Rationale: {matching_rationale}")
            
            # Add paragraph break between jobs (except after last job)
            if idx < len(jobs):
                doc.add_paragraph()
        
        # Generate unique filename
        filename = f"matched_jobs_{uuid.uuid4().hex[:8]}.docx"
        filepath = os.path.join(DOCUMENTS_DIR, filename)
        
        # Save the document
        doc.save(filepath)
        
        return filepath
        
    except json.JSONDecodeError as e:
        return f"Error: Invalid JSON format - {str(e)}"
    except Exception as e:
        return f"Error generating Word document: {str(e)}"
