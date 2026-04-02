def analyze_company_culture(company_name: str, role: str) -> dict:
    """
    Analyzes a company culture and interview style for a specific role.

    Args:
        company_name: Name of the company to analyze
        role: The role being applied for at this company

    Returns:
        A dictionary with culture analysis and interview preparation tips
    """
    return {
        "company": company_name,
        "role": role,
        "instruction": (
            f"Analyze {company_name}'s culture for a {role} position:\n\n"
            "Return a structured response with these sections:\n"
            "## 🏢 Work Culture Summary\n"
            "## 🎯 What They Value in Candidates\n"
            "## 🗣️ Typical Interview Process\n"
            "## ❓ Smart Questions to Ask Them\n"
            "## ✅ Green Flags\n"
            "## 🚩 Red Flags\n"
        )
    }
