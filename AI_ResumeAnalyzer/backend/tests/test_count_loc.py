from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.count_loc import count_loc, summarize_loc


def test_count_loc_excludes_tests_and_comments(tmp_path):
    src = tmp_path / "backend"
    src.mkdir()
    (src / "app.py").write_text("# comment\nx = 1\n\ny = 2\n", encoding="utf-8")

    tests_dir = src / "tests"
    tests_dir.mkdir()
    (tests_dir / "test_app.py").write_text("assert True\n", encoding="utf-8")

    fe = tmp_path / "frontend"
    fe.mkdir()
    (fe / "__tests__").mkdir()
    (fe / "__tests__" / "App.test.tsx").write_text("expect(1).toBe(1);\n", encoding="utf-8")
    (fe / "App.tsx").write_text("// header\nexport const App = () => null;\n", encoding="utf-8")

    assert count_loc(src, (".py",)) == 2
    assert summarize_loc(tmp_path) == {"backend_loc": 2, "frontend_loc": 1, "total_loc": 3}
