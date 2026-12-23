import io
import re
from typing import Dict, List

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

try:
    from docx import Document
except ImportError:
    Document = None

# Real skills list for matching
REAL_SKILLS = [
    "Python", "Java", "JavaScript", "TypeScript", "React", "Angular", "Vue",
    "Node.js", "Express", "Django", "Flask", "FastAPI", "Spring Boot",
    "SQL", "MySQL", "PostgreSQL", "MongoDB", "Redis", "AWS", "Azure", "GCP",
    "Docker", "Kubernetes", "CI/CD", "Git", "Machine Learning", "Data Science",
    "NLP", "TensorFlow", "PyTorch", "Pandas", "NumPy", "Scikit-Learn", "C++", "C#",
]

REAL_JOBS = [
    {"title": "Senior Frontend Developer", "company": "TechNova", "required": ["React", "JavaScript", "TypeScript", "HTML", "CSS"]},
    {"title": "Backend Python Engineer", "company": "DataFlow", "required": ["Python", "FastAPI", "Django", "SQL", "PostgreSQL", "Docker"]},
    {"title": "Full Stack Developer", "company": "WebSphere", "required": ["React", "Node.js", "TypeScript", "MongoDB", "AWS"]},
    {"title": "Data Scientist", "company": "AI Dynamics", "required": ["Python", "Machine Learning", "Pandas", "Scikit-Learn", "SQL"]},
    {"title": "DevOps Engineer", "company": "CloudScale", "required": ["Docker", "Kubernetes", "AWS", "CI/CD", "Linux", "Python"]},
]

SECTION_KEYWORDS: Dict[str, tuple[str, ...]] = {
    "Summary": ("summary", "objective", "profile", "about me"),
    "Experience": ("experience", "employment", "work history", "career"),
    "Education": ("education", "academic", "university", "degree", "bachelor", "master"),
    "Skills": ("skills", "technologies", "tech stack", "competencies"),
    "Projects": ("projects", "portfolio", "publications"),
}

_SKILL_PATTERNS = {
    skill: re.compile(rf"(?<![A-Za-z0-9_]){re.escape(skill.lower())}(?![A-Za-z0-9_])")
    for skill in REAL_SKILLS
}
_METRIC_PATTERN = re.compile(r"\b\d+(?:\.\d+)?%|\$\d[\d,]*(?:[kKmMbB])?|\b\d+\+?\s+(?:years?|yrs?|months?|users?|clients?|projects?|engineers?|ms|x)\b", re.IGNORECASE)


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract concatenated text from all pages of a PDF byte payload."""
    if pdfplumber is None:
        return ""
    text_parts: List[str] = []
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text_parts.append(extracted)
    except Exception as exc:
        print("PDF parsing error:", exc)
    return "\n".join(text_parts)


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract concatenated paragraph text from a DOCX byte payload."""
    if Document is None:
        return ""
    text_parts: List[str] = []
    try:
        doc = Document(io.BytesIO(file_bytes))
        for para in doc.paragraphs:
            if para.text:
                text_parts.append(para.text)
    except Exception as exc:
        print("DOCX parsing error:", exc)
    return "\n".join(text_parts)


def extract_skills(text: str) -> List[str]:
    """Identify known technical skills using token-boundary matching."""
    text_lower = text.lower()
    return [skill for skill, pattern in _SKILL_PATTERNS.items() if pattern.search(text_lower)]


def detect_sections(text: str) -> List[str]:
    """Detect standard resume sections present in extracted text."""
    text_lower = text.lower()
    return [
        section
        for section, keywords in SECTION_KEYWORDS.items()
        if any(re.search(rf"\b{re.escape(kw)}\b", text_lower) for kw in keywords)
    ]


def build_recommendations(
    found_skills: List[str],
    detected_sections: List[str],
    quantified_metrics_count: int,
    word_count: int,
) -> List[str]:
    """Generate actionable, deterministic resume improvement recommendations."""
    recommendations: List[str] = []
    if quantified_metrics_count < 2:
        recommendations.append("Add quantifiable metrics (%, $, or counts) to your experience bullet points.")
    if "Summary" not in detected_sections:
        recommendations.append("Include a concise 2-3 sentence professional summary near the top.")
    if len(found_skills) < 5:
        recommendations.append("Expand your technical skills section with relevant frameworks and tools.")
    if word_count < 150:
        recommendations.append("Add more detail on project scope, architecture, and outcomes.")
    if not recommendations:
        recommendations.append("Strong keyword and section coverage; tailor keywords to each target role.")
    return recommendations


def calculate_resume_score(
    skills_count: int,
    sections_count: int,
    metrics_count: int,
    word_count: int,
) -> int:
    """Compute a deterministic 0-100 ATS score from resume quality signals."""
    if word_count == 0:
        return 0
    skill_score = min(50, skills_count * 7)
    section_score = min(25, sections_count * 5)
    metric_score = min(15, metrics_count * 5)
    length_score = 10 if 150 <= word_count <= 1200 else 5
    return min(100, skill_score + section_score + metric_score + length_score)


def process_resume_file(file_bytes: bytes, filename: str) -> dict:
    """Parse a resume file and compute skills, ATS score, and job matches."""
    lower_name = filename.lower()
    if lower_name.endswith(".pdf"):
        text = extract_text_from_pdf(file_bytes)
    elif lower_name.endswith(".docx"):
        text = extract_text_from_docx(file_bytes)
    else:
        text = file_bytes.decode("utf-8", errors="ignore")

    found_skills = extract_skills(text)
    found_skills_lower = {skill.lower() for skill in found_skills}
    detected_sections = detect_sections(text)
    quantified_metrics_count = len(_METRIC_PATTERN.findall(text))
    word_count = len(text.split())

    matched_jobs = []
    for job in REAL_JOBS:
        required = job["required"]
        matched = [req for req in required if req.lower() in found_skills_lower]
        missing = [req for req in required if req.lower() not in found_skills_lower]
        match_percentage = int((len(matched) / len(required)) * 100) if required else 0

        matched_jobs.append({
            "title": job["title"],
            "company": job["company"],
            "match_score": match_percentage,
            "matched_skills": matched,
            "missing_skills": missing,
        })

    matched_jobs.sort(key=lambda item: item["match_score"], reverse=True)
    overall_score = calculate_resume_score(
        skills_count=len(found_skills),
        sections_count=len(detected_sections),
        metrics_count=quantified_metrics_count,
        word_count=word_count,
    )
    recommendations = build_recommendations(
        found_skills=found_skills,
        detected_sections=detected_sections,
        quantified_metrics_count=quantified_metrics_count,
        word_count=word_count,
    )

    return {
        "filename": filename,
        "extracted_text_preview": text[:200] + "..." if len(text) > 200 else text,
        "raw_text": text[:4000],
        "overall_score": overall_score,
        "skills_found": found_skills,
        "detected_sections": detected_sections,
        "quantified_metrics_count": quantified_metrics_count,
        "word_count": word_count,
        "recommendations": recommendations,
        "top_jobs": matched_jobs[:3],
    }
