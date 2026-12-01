# System Architecture Document
## Code Intelligence System

### 1. Introduction

The Code Intelligence System is a Python-based static code analysis and security scanning application. It analyzes Python source code repositories to understand code structure, measure complexity, identify potential security issues, and generate reports.

### 2. System Architecture

The application follows a modular architecture. Each module performs a specific task in the code analysis process.

```text
              USER
                |
                v
          main.py
       (Main Controller)
                |
                v
          scanner.py
      (Find Python Files)
                |
                v
        Python Source Files
                |
          +-----+-----+
          |           |
          v           v
    code_analyzer  security_scanner
       .py             .py
          |           |
          v           v
     Python AST      Bandit
       Radon         Security
     Complexity      Findings
          |           |
          +-----+-----+
                |
                v
       report_generator.py
                |
          +-----+-----+
          |           |
          v           v
       HTML Report  JSON Report
```

### 3. Main Components

#### 3.1 Main Controller – main.py

- Starts the application.
- Accepts the source project directory from the user.
- Calls the scanning and analysis modules.
- Collects analysis and security results.
- Generates final reports.

#### 3.2 File Scanner – scanner.py

- Scans the selected project directory.
- Finds Python source files.
- Excludes folders such as venv, .git, and __pycache__.

#### 3.3 Code Analyzer – code_analyzer.py

- Uses Python AST to parse source code.
- Extracts functions, classes, and imports.
- Counts source code lines.
- Uses Radon to calculate cyclomatic complexity.
- Assigns complexity ranks.

#### 3.4 Security Scanner – security_scanner.py

- Uses Bandit to scan Python files.
- Collects potential security findings.
- Extracts finding severity and related details.
- Returns security scan results in JSON-compatible format.

#### 3.5 Report Generator – report_generator.py

- Collects code analysis and security results.
- Calculates a project-defined risk score.
- Generates an HTML report.
- Generates a JSON report.

### 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Python AST | Source code structure analysis |
| Radon | Cyclomatic complexity analysis |
| Bandit | Python security scanning |
| HTML | Report presentation |
| JSON | Structured report data |
| VS Code | Development environment |
| Git | Source repository management |

### 5. Data Flow

1. User enters the source repository path.
2. The scanner discovers Python files.
3. The code analyzer extracts structural information.
4. Radon calculates code complexity.
5. Bandit checks for potential security issues.
6. Results are collected by the main controller.
7. The report generator calculates the custom risk score.
8. HTML and JSON reports are saved in the reports directory.

### 6. Risk Assessment

The system calculates a custom risk score based on security finding severity and finding density.

The score is a project-defined heuristic and is not an official CVSS score.

Bandit findings are potential issues and require manual review before being treated as confirmed vulnerabilities.

### 7. Testing and Evaluation

The current implementation was executed against the official Scrapy repository.

Reported execution results:

- Python files analyzed: 557
- Bandit findings reported: 7,049
- HIGH findings: 16
- MEDIUM findings: 26
- LOW findings: 7,007
- Custom risk score: 55/100
- Risk level: HIGH

These are automated scanner results, not manually confirmed vulnerabilities.

### 8. Current Limitations

- Currently supports Python source code analysis.
- Does not currently analyze APK, AAB, or APPX binaries.
- Does not currently generate call graphs or execution-flow diagrams.
- Does not currently provide AI-generated explanations.
- Does not currently provide interactive code exploration.
- Does not currently perform multi-language analysis.

### 9. Future Enhancements

- Support additional programming languages.
- Add function relationship and call graph analysis.
- Add CWE and OWASP mapping for validated findings.
- Add AI-assisted explanations.
- Improve bug and performance analysis.
- Add interactive report exploration.
- Extend analysis to supported application binary formats.

### 10. Conclusion

The Code Intelligence System provides a modular foundation for Python source code analysis and security scanning. It combines AST-based code structure extraction, complexity measurement, Bandit security checks, and automated report generation. The current implementation can be extended with advanced code intelligence capabilities in future versions.