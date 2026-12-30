from typing import List, Dict


def generate_interview_questions(missing_skills: List[str], matched_skills: List[str]) -> List[Dict[str, str]]:
    """Generate targeted technical and behavioral prompts from resume skill gaps."""
    prompts: List[Dict[str, str]] = []
    for sk in missing_skills[:3]:
        prompts.append({
            "type": "gap_assessment",
            "skill": sk,
            "question": f"How would you approach ramping up on {sk} for a production project?",
        })
    for sk in matched_skills[:2]:
        prompts.append({
            "type": "deep_dive",
            "skill": sk,
            "question": f"Walk through a challenging problem you solved using {sk} and its measurable impact.",
        })
    return prompts
