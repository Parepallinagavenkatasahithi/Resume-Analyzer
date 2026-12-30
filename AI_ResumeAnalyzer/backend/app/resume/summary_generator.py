from typing import List


def generate_executive_summary(role: str, years: float, top_skills: List[str]) -> str:
    """Build a concise, deterministic 2-sentence resume summary."""
    clean_role = (role or "Software Professional").strip()
    skills = [s.strip() for s in top_skills if s.strip()][:4]
    skill_str = ", ".join(skills) if skills else "modern software engineering practices"
    yr_str = f"{years:g}+ years" if years and years > 0 else "hands-on project experience"
    return (
        f"Results-driven {clean_role} with {yr_str} delivering reliable, scalable solutions. "
        f"Core strengths include {skill_str}, with a focus on measurable quality and maintainability."
    )
