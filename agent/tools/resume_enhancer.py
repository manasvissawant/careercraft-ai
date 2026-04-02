def enhance_resume_bullets(bullet_points: str, target_role: str, industry: str) -> dict:
    """
    Enhances weak resume bullet points to be ATS optimized and impactful.

    Args:
        bullet_points: Current resume bullet points, one per line
        target_role: The job role being applied for
        industry: The industry context such as tech, finance, or marketing

    Returns:
        Enhanced ATS-optimized bullet points with before and after comparison
    """
    return {
        "bullet_points": bullet_points,
        "target_role": target_role,
        "industry": industry,
        "instruction": (
            f"Enhance these resume bullets for a {target_role} role in {industry}:\n\n"
            f"{bullet_points}\n\n"
            "## 📄 Enhanced Resume Bullets\n"
            "For each bullet show:\n"
            "**Before:** original bullet\n"
            "**After:** enhanced bullet\n"
            "**Why:** one line explanation of what changed\n\n"
            "Rules:\n"
            "- Start with strong action verbs\n"
            "- Add quantified impact (%, numbers, time saved)\n"
            "- Use ATS-friendly keywords\n"
            "- Keep to 1-2 lines each"
        )
    }
