
import json
import os
import html
from datetime import datetime


def generate_report(analysis_results, security_results):
    """Generate JSON and HTML reports for code analysis."""

    os.makedirs("reports", exist_ok=True)

    # Count security findings by severity
    severity_counts = {
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    total_issues = 0

    for result in security_results:
        for finding in result.get("findings", []):
            total_issues += 1

            severity = str(
                finding.get("issue_severity", "UNKNOWN")
            ).upper()

            if severity in severity_counts:
                severity_counts[severity] += 1

    # Calculate project-defined risk score
    total_files = max(len(analysis_results), 1)

    weighted_findings = (
        severity_counts["HIGH"] * 10
        + severity_counts["MEDIUM"] * 5
        + severity_counts["LOW"]
    )

    severity_score = (
        weighted_findings / (total_issues * 10) * 100
        if total_issues > 0 else 0
    )

    finding_density_score = min(
        100,
        (total_issues / total_files) * 10
    )

    risk_score = round(
        (severity_score + finding_density_score) / 2
    )

    if risk_score >= 70:
        risk_level = "CRITICAL"
    elif risk_score >= 40:
        risk_level = "HIGH"
    elif risk_score >= 20:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # Prepare JSON report
    report = {
        "project_name": "Code Intelligence System",
        "generated_at": datetime.now().isoformat(),
        "total_files_analyzed": len(analysis_results),
        "total_security_findings": total_issues,
        "severity_counts": severity_counts,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "risk_score_note": (
            "Project-defined heuristic, not an official CVSS score."
        ),
        "analysis_results": analysis_results,
        "security_results": security_results
    }

    json_path = "reports/analysis_report.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    # Generate code analysis table
    rows = ""

    for item in analysis_results:
        complexity_items = item.get("complexity", [])

        max_complexity = max(
            [
                c.get("complexity", 0)
                for c in complexity_items
            ],
            default=0
        )

        rows += f"""
        <tr>
            <td>{html.escape(os.path.basename(item.get('file', '')))}</td>
            <td>{item.get('lines', 0)}</td>
            <td>{len(item.get('functions', []))}</td>
            <td>{len(item.get('classes', []))}</td>
            <td>{max_complexity}</td>
            <td>{html.escape(str(item.get('status', 'Unknown')))}</td>
        </tr>
        """

    # Generate security findings table
    security_rows = ""

    for result in security_results:
        for finding in result.get("findings", []):

            cwe = finding.get("cwe_mapping", {})

            if not isinstance(cwe, dict):
                cwe = {}

            security_rows += f"""
            <tr>
                <td>{html.escape(os.path.basename(finding.get('filename', '')))}</td>
                <td>{finding.get('line_number', 0)}</td>
                <td>{html.escape(str(finding.get('issue_severity', 'Unknown')))}</td>
                <td>{html.escape(str(finding.get('test_id', '')))}</td>
                <td>{html.escape(str(cwe.get('cwe', 'Not Mapped')))}</td>
                <td>{html.escape(str(cwe.get('name', 'Manual Review Required')))}</td>
                <td>{html.escape(str(finding.get('issue_text', '')))}</td>
            </tr>
            """

    if not security_rows:
        security_rows = """
        <tr>
            <td colspan="7">No Bandit findings were reported.</td>
        </tr>
        """

    # Generate HTML report
    html_path = "reports/analysis_report.html"

    page = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Code Intelligence System Report</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                padding: 25px;
                background: #f5f5f5;
                color: #222;
            }}

            h1, h2 {{
                color: #222;
            }}

            .summary {{
                background: white;
                padding: 20px;
                margin-bottom: 20px;
                border-radius: 8px;
            }}

            .risk {{
                font-size: 24px;
                font-weight: bold;
            }}

            .table-container {{
                overflow-x: auto;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                background: white;
                margin-bottom: 30px;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}

            th {{
                background: #222;
                color: white;
            }}

            tr:nth-child(even) {{
                background: #f2f2f2;
            }}
        </style>
    </head>

    <body>

        <h1>Code Intelligence System Report</h1>

        <div class="summary">

            <h2>Project Summary</h2>

            <p>Total Files Analyzed:
                <b>{len(analysis_results)}</b>
            </p>

            <p>Total Security Findings:
                <b>{total_issues}</b>
            </p>

            <h2>Risk Summary</h2>

            <p class="risk">
                Risk Score: {risk_score}/100
            </p>

            <p>Risk Level:
                <b>{risk_level}</b>
            </p>

            <p>HIGH Findings:
                <b>{severity_counts['HIGH']}</b>
            </p>

            <p>MEDIUM Findings:
                <b>{severity_counts['MEDIUM']}</b>
            </p>

            <p>LOW Findings:
                <b>{severity_counts['LOW']}</b>
            </p>

            <p>
                <small>
                    Risk score is a project-defined heuristic,
                    not an official CVSS score. Bandit findings
                    require manual validation.
                </small>
            </p>

        </div>

        <h2>Code Analysis</h2>

        <div class="table-container">
        <table>
            <tr>
                <th>File</th>
                <th>Lines</th>
                <th>Functions</th>
                <th>Classes</th>
                <th>Max Complexity</th>
                <th>Status</th>
            </tr>

            {rows}

        </table>
        </div>

        <h2>Security Findings (Bandit + CWE Mapping)</h2>

        <div class="table-container">
        <table>
            <tr>
                <th>File</th>
                <th>Line</th>
                <th>Severity</th>
                <th>Test ID</th>
                <th>CWE ID</th>
                <th>CWE Description</th>
                <th>Finding</th>
            </tr>

            {security_rows}

        </table>
        </div>

    </body>
    </html>
    """

    with open(html_path, "w", encoding="utf-8") as file:
        file.write(page)

    return json_path, html_path
