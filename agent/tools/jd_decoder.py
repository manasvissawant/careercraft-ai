def decode_job_description(job_description: str, experience_level: str) -> dict:
    """
    Decodes a job description to extract key insights for a candidate.

    Args:
        job_description: The full text of the job description
        experience_level: Candidate experience level - fresher, mid, or senior

    Returns:
        A dictionary with decoded insights about the job
    """
    return {
        "job_description": job_description,
        "experience_level": experience_level,
        "instruction": (
            f"Analyze this job description for a {experience_level} candidate:\n\n"
            f"{job_description}\n\n"
            "Return a structured response with these sections:\n"
            "## 🔍 What They Really Want\n"
            "## ✅ Must-Have Skills\n"
            "## 💡 Nice-to-Have Skills\n"
            "## 🚩 Red Flags\n"
            "## 👤 Ideal Candidate Profile\n"
            "## 💰 Salary Range Hints\n"
            "Be direct, honest, and practical."
        )
    }
