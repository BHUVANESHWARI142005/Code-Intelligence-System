import subprocess
import json

from src.security_mapping import get_cwe_mapping


def scan_security(file_path):
    """Scan a Python file using Bandit and add CWE mapping."""

    try:
        result = subprocess.run(
            ["bandit", "-f", "json", file_path],
            capture_output=True,
            text=True
        )

        if result.stdout.strip():
            report = json.loads(result.stdout)

            findings = []

            for finding in report.get("results", []):
                finding["cwe_mapping"] = get_cwe_mapping(
                    finding.get("test_id", "")
                )
                findings.append(finding)

            return {
                "file": file_path,
                "issues_found": len(findings),
                "findings": findings,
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