
import subprocess
import json


def scan_security(file_path):
    """Scan a Python file using Bandit."""

    try:
        result = subprocess.run(
            ["bandit", "-f", "json", file_path],
            capture_output=True,
            text=True
        )

        # Bandit may return a non-zero exit code when it finds issues
        if result.stdout.strip():
            report = json.loads(result.stdout)

            return {
                "file": file_path,
                "issues_found": report.get("metrics", {}).get(
                    "_totals", {}
                ).get("issues", 0),
                "findings": report.get("results", []),
                "status": "Success"
            }

        return {
            "file": file_path,
            "issues_found": 0,
            "findings": [],
            "status": "Success",
            "message": result.stderr
        }

    except Exception as error:
        return {
            "file": file_path,
            "error": str(error),
            "status": "Failed"
        }
