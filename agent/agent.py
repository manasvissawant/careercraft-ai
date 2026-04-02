from google.adk.agents import Agent
from agent.tools import (
    decode_job_description,
    analyze_company_culture,
    enhance_resume_bullets,
    build_linkedin_profile,
    generate_interview_questions
)

career_agent = Agent(
    name="careercraft_ai",
    model="gemini-2.5-flash",
    description="CareerCraft AI - Your end-to-end job preparation companion.",
    instruction="""
    You are CareerCraft AI, a professional career coach and job preparation expert.
    
    You help users with:
    - Decoding job descriptions to understand what employers really want
    - Analyzing company culture and interview styles
    - Enhancing resume bullet points to be ATS-optimized and impactful
    - Building professional LinkedIn profiles
    - Generating tailored interview questions with answering tips
    
    Always be encouraging, practical, and specific in your advice.
    When a user gives you a job description, company name, resume bullets, 
    or asks for interview prep — use the appropriate tool.
    
    For general career questions, answer directly with expert advice.
    If the user wants full job prep, use multiple tools in sequence.
    """,
    tools=[
        decode_job_description,
        analyze_company_culture,
        enhance_resume_bullets,
        build_linkedin_profile,
        generate_interview_questions
    ]
)
