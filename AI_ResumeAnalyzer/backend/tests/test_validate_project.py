from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.validate_project import collect_project_checks, validate_project


def test_collect_project_checks_all_pass_for_repo():
    checks = collect_project_checks(ROOT_DIR)
    assert len(checks) >= 15
    assert all(checks.values()), f"Failed checks: {[k for k, v in checks.items() if not v]}"
    assert validate_project(ROOT_DIR) is True


def test_collect_project_checks_fails_on_empty_dir(tmp_path):
    checks = collect_project_checks(tmp_path)
    assert any(not passed for passed in checks.values())
    assert validate_project(tmp_path) is False
