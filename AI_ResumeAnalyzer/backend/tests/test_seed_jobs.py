from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from data.jobs.seed_jobs import match_resume_skills_to_seed_jobs, search_seed_jobs


def test_search_seed_jobs_filters_by_query_and_location():
    matches = search_seed_jobs(query="Data Scientist", location="Location 1", limit=5)
    assert len(matches) >= 1
    assert all("Data Scientist" in m["title"] for m in matches)
    assert all("Location 1" in m["location"] for m in matches)


def test_match_resume_skills_to_seed_jobs_ranks_matches():
    ranked = match_resume_skills_to_seed_jobs(
        ["Programming Languages Skill 1", "Web Frameworks Skill 1"],
        limit=3,
    )
    assert len(ranked) >= 1
    assert ranked[0]["id"] == 1
    assert ranked[0]["match_score"] == 100
    assert ranked[0]["missing_skills"] == []
    assert match_resume_skills_to_seed_jobs([]) == []
