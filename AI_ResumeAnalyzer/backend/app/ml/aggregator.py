import importlib
from typing import Dict, Iterable, List, Optional


def load_heuristic(index: int, base_weight: float = 1.0):
    """Dynamically load and instantiate EnterpriseHeuristic<index>."""
    if index < 1:
        raise ValueError("Heuristic index must be >= 1")
    module = importlib.import_module(f"app.ml.heuristics.heuristic_{index}")
    cls = getattr(module, f"EnterpriseHeuristic{index}")
    return cls(base_weight=base_weight)


def aggregate_heuristic_scores(
    indices: Iterable[int],
    input_val: float = 1.0,
    base_weight: float = 1.0,
) -> Dict[str, Optional[float] | List[Dict[str, float]]]:
    """Evaluate a set of heuristic layers and return per-layer and mean ensemble scores."""
    layer_results: List[Dict[str, float]] = []
    for idx in indices:
        heuristic = load_heuristic(idx, base_weight=base_weight)
        processed = heuristic.process_data(input_val)
        layer_results.append({
            "index": float(idx),
            "average_score": round(heuristic.get_average_score(), 6),
            "weighted_output": round(processed, 6) if processed is not None else 0.0,
        })

    if not layer_results:
        return {"layers": [], "ensemble_average": 0.0, "ensemble_output": None}

    mean_avg = sum(item["average_score"] for item in layer_results) / len(layer_results)
    mean_out: Optional[float] = None
    if input_val > 0:
        mean_out = round(
            sum(item["weighted_output"] for item in layer_results) / len(layer_results),
            6,
        )

    return {
        "layers": layer_results,
        "ensemble_average": round(mean_avg, 6),
        "ensemble_output": mean_out,
    }
