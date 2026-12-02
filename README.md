# Code Intelligence System

A Python-based source code analysis and security scanning tool that helps developers understand code structure, identify potential security issues, and generate analysis reports.

## Project Overview

The Code Intelligence System analyzes Python source code repositories using static analysis techniques.

It scans Python files, extracts code structure, calculates cyclomatic complexity, detects potential security issues, and generates HTML and JSON reports.

## Features

- **Python File Scanning:** Finds Python files in a project directory.
- **Code Structure Analysis:** Identifies functions, classes, and imports using Python AST.
- **Complexity Analysis:** Calculates cyclomatic complexity using Radon.
- **Security Scanning:** Uses Bandit to identify potential security issues.
- **Risk Assessment:** Generates a project-defined risk score based on detected findings.
- **Report Generation:** Creates HTML and JSON analysis reports.

## Technologies Used

- Python 3.12
- Python AST
- Radon
- Bandit
- HTML
- JSON

## Project Structure

Code_Intelligence_System/
│
├── src/
│   ├── __init__.py
│   ├── scanner.py
│   ├── code_analyzer.py
│   ├── security_scanner.py
│   └── report_generator.py
│
├── tests/
│   └── test_code_intelligence.py
│
├── main.py
├── requirements.txt
├── README.md
├── SYSTEM_ARCHITECTURE.md
└── .gitignore

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/scrapy/scrapy.git
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python main.py
```

Enter the source code project folder path when prompted.

Example:

```text
Enter project folder path:
C:\Users\YourName\Code_Intelligence_System\scrapy
```

The system will scan Python files, analyze their structure and complexity, run Bandit security checks, and generate reports.

## Generated Reports

The system generates two reports inside the `reports/` directory:

- `analysis_report.html` – Readable HTML report.
- `analysis_report.json` – Structured JSON report.

## Risk Assessment

The system calculates a project-defined risk score using security finding severity and finding density.

**Note:** This score is a custom heuristic and is not an official CVSS score. Bandit findings are potential issues and require manual validation.

## Current Scope and Limitations

- Currently supports Python source code analysis.
- Uses static analysis; it does not execute the analyzed application.
- Does not currently perform APK/AAB/APPX binary analysis.
- Advanced AI explanations and interactive code exploration are not currently implemented.

## Target Repository

The project was tested against the official Scrapy repository:

https://github.com/scrapy/scrapy

## Author

Software Engineering Intern Assessment Project

**Project:** Code Intelligence System