from app.nlp.skill_clusters import cluster_skills


def test_cluster_skills():
    res = cluster_skills(["Python", "React", "Docker", "PyTorch", "Figma"])
    assert res["backend"] == ["Python"]
    assert res["frontend"] == ["React"]
    assert res["cloud_devops"] == ["Docker"]
    assert res["data_ml"] == ["PyTorch"]
    assert res["other"] == ["Figma"]
