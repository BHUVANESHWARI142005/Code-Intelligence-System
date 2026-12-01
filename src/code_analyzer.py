
import ast
from radon.complexity import cc_visit, cc_rank


def analyze_python_file(file_path):
    """Analyze Python code structure and complexity."""

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()

        tree = ast.parse(source_code)

        functions = []
        classes = []
        imports = []

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions.append(node.name)

            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)

            elif isinstance(node, ast.Import):
                for item in node.names:
                    imports.append(item.name)

            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")

        # Calculate cyclomatic complexity using Radon
        complexity_blocks = cc_visit(source_code)

        complexity = []

        for block in complexity_blocks:
            complexity.append({
                "name": block.name,
                "type": block.__class__.__name__,
                "complexity": block.complexity,
                "rank": cc_rank(block.complexity)
            })

        return {
            "file": file_path,
            "lines": len(source_code.splitlines()),
            "functions": functions,
            "classes": classes,
            "imports": imports,
            "complexity": complexity,
            "status": "Success"
        }

    except Exception as error:
        return {
            "file": file_path,
            "error": str(error),
            "status": "Failed"
        }
