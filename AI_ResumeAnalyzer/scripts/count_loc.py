import argparse
import json
import os
from pathlib import Path
from typing import Dict, Tuple

EXCLUDED_DIRS = {
    ".git",
    "node_modules",
    "build",
    "dist",
    "cache",
    "__pycache__",
    "__tests__",
    ".pytest_cache",
    ".ruff_cache",
    "venv",
    ".venv",
    "env",
    "tests",
}


def count_loc(directory: str | os.PathLike[str], extensions: Tuple[str, ...]) -> int:
    """Count non-empty, non-single-line-comment lines under a directory."""
    total_loc = 0
    for root, dirs, files in os.walk(directory):
        dirs[:] = [
            d
            for d in dirs
            if d not in EXCLUDED_DIRS and not d.endswith("_tests") and not d.startswith(".")
        ]
        for filename in files:
            if not filename.endswith(extensions):
                continue
            filepath = os.path.join(root, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as handle:
                    valid_lines = [
                        line
                        for line in handle
                        if line.strip() and not line.strip().startswith(("#", "//", "/*"))
                    ]
                    total_loc += len(valid_lines)
            except OSError:
                continue
    return total_loc


def summarize_loc(root: Path | None = None) -> Dict[str, int]:
    """Compute backend, frontend, and combined production LOC totals."""
    base = root or Path(__file__).resolve().parents[1]
    backend_loc = count_loc(base / "backend", (".py",))
    frontend_loc = count_loc(base / "frontend", (".ts", ".tsx", ".js", ".jsx", ".css"))
    return {
        "backend_loc": backend_loc,
        "frontend_loc": frontend_loc,
        "total_loc": backend_loc + frontend_loc,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Count production lines of code.")
    parser.add_argument("--json", action="store_true", help="Emit summary as JSON.")
    args = parser.parse_args()

    summary = summarize_loc()
    if args.json:
        print(json.dumps(summary))
    else:
        print(f"Backend LOC: {summary['backend_loc']}")
        print(f"Frontend LOC: {summary['frontend_loc']}")
        print(f"Total Meaningful Production LOC: {summary['total_loc']}")


if __name__ == "__main__":
    main()
