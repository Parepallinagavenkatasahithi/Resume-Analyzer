import ast
from pathlib import Path
import sys
from typing import Dict


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _python_syntax_ok(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        ast.parse(path.read_text(encoding="utf-8"))
        return True
    except SyntaxError:
        return False


def collect_project_checks(root: Path = PROJECT_ROOT) -> Dict[str, bool]:
    """Run deterministic structural and syntax checks across the project."""
    required_paths = {
        "Frontend package manifest exists": root / "frontend" / "package.json",
        "Frontend App entrypoint exists": root / "frontend" / "src" / "App.tsx",
        "Backend FastAPI entrypoint exists": root / "backend" / "app" / "main.py",
        "Backend API routes exist": root / "backend" / "app" / "api" / "routes.py",
        "Database models exist": root / "backend" / "app" / "models" / "database.py",
        "Resume NLP parser exists": root / "backend" / "app" / "nlp" / "parser.py",
        "ATS rules module exists": root / "backend" / "app" / "resume" / "ats_rules.py",
        "Seed jobs dataset exists": root / "data" / "jobs" / "seed_jobs.py",
        "Backend tests exist": root / "backend" / "tests" / "test_api.py",
        "Frontend tests exist": root / "frontend" / "src" / "__tests__" / "App.test.tsx",
        "Dockerfile exists": root / "Dockerfile",
        "Docker Compose config exists": root / "docker-compose.yml",
        "CI workflow config exists": root / ".github" / "workflows" / "ci.yml",
        "README exists": root / "README.md",
    }

    checks: Dict[str, bool] = {
        label: path.is_file() for label, path in required_paths.items()
    }
    checks["Core backend Python syntax valid"] = all(
        _python_syntax_ok(root / rel)
        for rel in (
            "backend/app/main.py",
            "backend/app/api/routes.py",
            "backend/app/models/database.py",
            "backend/app/nlp/parser.py",
        )
    )
    return checks


def validate_project(root: Path = PROJECT_ROOT) -> bool:
    """Print validation summary and return True if all checks pass."""
    checks = collect_project_checks(root)
    passed = sum(1 for status in checks.values() if status)

    print("=== PROJECT VALIDATION ===")
    for label, status in checks.items():
        mark = "[x]" if status else "[ ]"
        print(f"{mark} {label}")

    print(f"\nFinal Score: {passed}/{len(checks)} passed.")
    return passed == len(checks)


if __name__ == "__main__":
    sys.exit(0 if validate_project() else 1)
