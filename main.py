
import os

from src.scanner import scan_directory
from src.code_analyzer import analyze_python_file
from src.security_scanner import scan_security
from src.report_generator import generate_report


def main():

    print("\n===================================")
    print("   CODE INTELLIGENCE SYSTEM")
    print("===================================\n")

    folder = input("Enter project folder path: ").strip()

    if not os.path.isdir(folder):
        print("Error: Folder does not exist!")
        return

    print("\n[1] Scanning Python files...")

    files = scan_directory(folder)

    print("Total Python files found:", len(files))

    analysis_results = []
    security_results = []

    for file_path in files:

        print("\nAnalyzing:", file_path)

        analysis = analyze_python_file(file_path)
        analysis_results.append(analysis)

        security = scan_security(file_path)
        security_results.append(security)

        print("Functions:", len(analysis.get("functions", [])))
        print("Classes:", len(analysis.get("classes", [])))
        print("Complexity Details:")

        for item in analysis.get("complexity", []):
            print(
                item["name"],
                "| Complexity:", item["complexity"],
                "| Rank:", item["rank"]
            )
        print("Security issues:", security.get("issues_found", 0))

    print("\n[2] Generating report...")

    json_path, html_path = generate_report(
        analysis_results,
        security_results
    )

    print("\n===================================")
    print("       SCAN COMPLETED")
    print("===================================")
    print("Files analyzed:", len(analysis_results))
    print("JSON Report:", json_path)
    print("HTML Report:", html_path)

if __name__ == "__main__":
    main()
