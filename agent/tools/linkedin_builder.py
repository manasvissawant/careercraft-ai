def build_linkedin_profile(current_role: str, skills: str, career_goals: str, years_experience: str) -> dict:
    """
    Builds an optimized LinkedIn profile for job seekers.

    Args:
        current_role: Current or target job title
        skills: Comma separated list of key professional skills
        career_goals: What the person wants to achieve in their career
        years_experience: Years of professional experience as a string

    Returns:
        Complete LinkedIn profile sections optimized for recruiter searches
    """
    return {
        "current_role": current_role,
        "skills": skills,
        "career_goals": career_goals,
        "years_experience": years_experience,
        "instruction": (
            f"Create a LinkedIn profile for a {current_role} with {years_experience} years experience:\n"
            f"Skills: {skills}\n"
            f"Goals: {career_goals}\n\n"
            "Return these sections:\n"
            "## 💼 Headline Options (3 variations)\n"
            "## 📝 About Section (300 words, first person)\n"
            "## 🛠️ Top 10 Skills to List\n"
            "## ⭐ Featured Section Ideas\n"
            "## 🤝 Connection Request Template\n"
        )
    }
