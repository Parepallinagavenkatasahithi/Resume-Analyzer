import pytest

from app.ml.aggregator import aggregate_heuristic_scores, load_heuristic


def test_load_heuristic_valid_and_invalid():
    layer = load_heuristic(1, base_weight=2.0)
    assert layer.metadata["layer"] == "H_1"
    assert layer.base_weight == 2.0

    with pytest.raises(ValueError):
        load_heuristic(0)


def test_aggregate_heuristic_scores_ensemble_and_non_positive_input():
    summary = aggregate_heuristic_scores([1, 2, 3], input_val=2.0)
    assert len(summary["layers"]) == 3
    assert isinstance(summary["ensemble_average"], float)
    assert summary["ensemble_output"] is not None

    non_pos = aggregate_heuristic_scores([1], input_val=0.0)
    assert non_pos["ensemble_output"] is None

    empty = aggregate_heuristic_scores([])
    assert empty["ensemble_average"] == 0.0
    assert empty["ensemble_output"] is None
