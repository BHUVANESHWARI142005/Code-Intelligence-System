from src.scanner import scan_directory
from src.security_scanner import scan_security
from src.report_generator import generate_report
from src.code_analyzer import analyze_python_file


def test_scanner_finds_python_files(tmp_path):
    sample = tmp_path / "sample.py"
    sample.write_text("print('Hello')", encoding="utf-8")

    files = scan_directory(str(tmp_path))

    assert len(files) == 1
    assert files[0].endswith("sample.py")


def test_scanner_ignores_venv(tmp_path):
    venv_folder = tmp_path / "venv"
    venv_folder.mkdir()

    (venv_folder / "ignored.py").write_text(
        "print('Ignored')", encoding="utf-8"
    )

    files = scan_directory(str(tmp_path))
    assert len(files) == 0


def test_code_analyzer_extracts_functions_and_classes(tmp_path):
    sample = tmp_path / "example.py"

    sample.write_text(
        'import os\n\nclass Student:\n'
        '    def display(self):\n        return "Hello"\n\n'
        'def add(a, b):\n    return a + b\n',
        encoding="utf-8"
    )

    result = analyze_python_file(str(sample))

    assert result["status"] == "Success"
    assert "Student" in result["classes"]
    assert "display" in result["functions"]
    assert "add" in result["functions"]
    assert "os" in result["imports"]
def test_security_scanner_runs_successfully(tmp_path):
    sample = tmp_path / "safe_code.py"

    sample.write_text(
        "value = 10\nprint(value)\n",
        encoding="utf-8"
    )

    result = scan_security(str(sample))

    assert result["status"] == "Success"
    assert isinstance(result["issues_found"], int)
    assert isinstance(result["findings"], list)
def test_report_generator_creates_reports(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    analysis_results = [
        {
            "file": "sample.py",
            "lines": 5,
            "functions": ["hello"],
            "classes": [],
            "complexity": [],
            "status": "Success"
        }
    ]

    security_results = [
        {
            "file": "sample.py",
            "issues_found": 0,
            "findings": [],
            "status": "Success"
        }
    ]

    json_path, html_path = generate_report(
        analysis_results,
        security_results
    )

    assert (tmp_path / json_path).exists()
    assert (tmp_path / html_path).exists()