from app.resume.career_recommender import recommend_career_paths


def test_recommend_career_paths_ranks_best_fit():
    paths = recommend_career_paths(["Python", "FastAPI", "PostgreSQL", "Docker", "SQL"])
    assert len(paths) >= 1
    assert paths[0]["role"] == "Backend Python Engineer"
    assert paths[0]["fit_percent"] == 83
    assert "Django" in paths[0]["recommended_skills"]


def test_recommend_career_paths_empty_skills():
    assert recommend_career_paths([]) == []
    assert recommend_career_paths(["   "]) == []
