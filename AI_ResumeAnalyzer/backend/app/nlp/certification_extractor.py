import re
from typing import List, Dict

CERT_PATTERNS: Dict[str, str] = {
    "AWS Certified Solutions Architect": r"\baws\s+(?:certified\s+)?solutions?\s+architect\b",
    "AWS Certified Developer": r"\baws\s+(?:certified\s+)?developer\b",
    "Google Cloud Professional": r"\b(?:gcp|google\s+cloud)\s+(?:certified\s+)?professional\b",
    "Azure Administrator (AZ-104)": r"\baz-104\b|\bazure\s+administrator\b",
    "CKA": r"\bcka\b|\bcertified\s+kubernetes\s+administrator\b",
    "CKAD": r"\bckad\b|\bcertified\s+kubernetes\s+application\s+developer\b",
    "PMP": r"\bpmp\b|\bproject\s+management\s+professional\b",
    "CISSP": r"\bcissp\b",
    "CompTIA Security+": r"\bsecurity\+\b|\bcomptia\s+security\+?\b",
    "CFA": r"\bcfa\b",
    "Scrum Master (CSM)": r"\bcsm\b|\bcertified\s+scrum\s+master\b",
    "Terraform Associate": r"\bterraform\s+associate\b",
}


def extract_certifications(text: str) -> List[str]:
    """Extract recognized professional certifications from resume text."""
    if not text:
        return []
    found: List[str] = []
    for label, pattern in CERT_PATTERNS.items():
        if re.search(pattern, text, flags=re.IGNORECASE):
            found.append(label)
    return found
