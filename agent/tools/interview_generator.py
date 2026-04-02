def generate_interview_questions(job_description: str, company_type: str, interview_round: str) -> dict:
    """
    Generates role specific interview questions with answering tips.

    Args:
        job_description: The full job description or role title
        company_type: Type of company such as startup, enterprise, or faang
        interview_round: Interview stage such as first, technical, or final

    Returns:
        Categorized interview questions with tips on how to answer each one
    """
    return {
        "job_description": job_description,
        "company_type": company_type,
        "interview_round": interview_round,
        "instruction": (
            f"Generate {interview_round} round interview questions for:\n"
            f"{job_description}\n"
            f"Company type: {company_type}\n\n"
            "## 🎯 Interview Questions\n"
            "### 💻 Technical Questions (5)\n"
            "### 🧠 Behavioral Questions (5)\n"
            "### 🔀 Situational Questions (3)\n"
            "### 🤝 Culture Fit Questions (3)\n"
            "### 🎲 Curveball Questions (2)\n\n"
            "For each question add:\n"
            "**Tip:** one sentence on how to answer it well"
        )
    }
