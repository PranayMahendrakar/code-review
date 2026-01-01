#!/usr/bin/env python3
"""
Code Review Automation - Llama-Based Code Analyzer
Identifies bugs, security vulnerabilities, and stylistic issues
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown
from pygments.lexers import get_lexer_for_filename, get_lexer_by_name
import os
import json
import re
from pathlib import Path

console = Console()

LANGUAGE_EXTENSIONS = {
    '.py': 'python', '.js': 'javascript', '.ts': 'typescript',
    '.java': 'java', '.cpp': 'cpp', '.c': 'c', '.cs': 'csharp',
    '.go': 'go', '.rs': 'rust', '.rb': 'ruby', '.php': 'php',
    '.swift': 'swift', '.kt': 'kotlin', '.scala': 'scala'
}

REVIEW_CATEGORIES = {
    "bugs": "Potential bugs and logic errors",
    "security": "Security vulnerabilities and risks",
    "style": "Code style and best practices",
    "performance": "Performance issues and optimizations",
    "maintainability": "Code maintainability and readability",
    "documentation": "Documentation and comments"
}

class CodeReviewer:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.review_history = []
        
    def detect_language(self, filepath: str) -> str:
        ext = os.path.splitext(filepath)[1].lower()
        return LANGUAGE_EXTENSIONS.get(ext, 'text')
    
    def read_file(self, filepath: str) -> str:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"
    
    def analyze_bugs(self, code: str, language: str) -> dict:
        prompt = f"""You are an expert code reviewer. Analyze this {language} code for potential bugs.

```{language}
{code}
```

Identify:
1. Logic errors
2. Null pointer/undefined issues
3. Off-by-one errors
4. Resource leaks
5. Race conditions
6. Infinite loops
7. Incorrect comparisons
8. Type mismatches

Return JSON:
{{
    "bugs_found": [
        {{
            "line": 10,
            "severity": "high/medium/low",
            "type": "bug type",
            "description": "what's wrong",
            "fix": "how to fix it"
        }}
    ],
    "summary": "overall assessment"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def analyze_security(self, code: str, language: str) -> dict:
        prompt = f"""You are a security expert. Analyze this {language} code for security vulnerabilities.

```{language}
{code}
```

Check for:
1. SQL Injection
2. XSS vulnerabilities
3. CSRF issues
4. Hardcoded secrets/credentials
5. Insecure cryptography
6. Path traversal
7. Command injection
8. Insecure deserialization
9. SSRF vulnerabilities
10. Authentication/Authorization flaws

Return JSON:
{{
    "vulnerabilities": [
        {{
            "line": 10,
            "severity": "critical/high/medium/low",
            "type": "vulnerability type",
            "cwe": "CWE-XXX if applicable",
            "description": "explanation",
            "remediation": "how to fix"
        }}
    ],
    "security_score": 85,
    "summary": "overall security assessment"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def analyze_style(self, code: str, language: str) -> dict:
        prompt = f"""You are a code style expert. Review this {language} code for style issues.

```{language}
{code}
```

Check for:
1. Naming conventions
2. Code formatting
3. Function/method length
4. Code duplication
5. Magic numbers/strings
6. Proper indentation
7. Import organization
8. Comment quality
9. Line length
10. Consistent style

Return JSON:
{{
    "style_issues": [
        {{
            "line": 10,
            "rule": "style rule violated",
            "issue": "what's wrong",
            "suggestion": "how to improve"
        }}
    ],
    "style_score": 75,
    "summary": "overall style assessment"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def analyze_performance(self, code: str, language: str) -> dict:
        prompt = f"""You are a performance optimization expert. Analyze this {language} code.

```{language}
{code}
```

Check for:
1. Time complexity issues (O(n²) when O(n) possible)
2. Memory inefficiencies
3. Unnecessary iterations
4. N+1 query problems
5. Missing caching opportunities
6. Inefficient data structures
7. Blocking operations
8. Unnecessary object creation
9. String concatenation in loops
10. Missing lazy loading

Return JSON:
{{
    "performance_issues": [
        {{
            "line": 10,
            "impact": "high/medium/low",
            "issue": "description",
            "current_complexity": "O(n²)",
            "suggested_complexity": "O(n)",
            "optimization": "how to improve"
        }}
    ],
    "performance_score": 70,
    "summary": "overall performance assessment"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def analyze_maintainability(self, code: str, language: str) -> dict:
        prompt = f"""You are a software architect. Analyze this {language} code for maintainability.

```{language}
{code}
```

Evaluate:
1. Single Responsibility Principle
2. DRY (Don't Repeat Yourself)
3. KISS (Keep It Simple)
4. Code modularity
5. Coupling and cohesion
6. Error handling
7. Testability
8. Configuration management
9. Dependency management
10. Code organization

Return JSON:
{{
    "maintainability_issues": [
        {{
            "line": 10,
            "principle": "violated principle",
            "issue": "description",
            "refactoring": "suggested improvement"
        }}
    ],
    "maintainability_score": 65,
    "cyclomatic_complexity": "low/medium/high",
    "summary": "overall maintainability assessment"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def suggest_refactoring(self, code: str, language: str) -> str:
        prompt = f"""You are an expert code reviewer. Refactor this {language} code to improve quality.

```{language}
{code}
```

Provide:
1. Refactored code with improvements
2. Explanation of each change
3. Before/after comparison for key changes

Return the improved code with inline comments explaining changes."""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return response['message']['content']
    
    def generate_tests(self, code: str, language: str) -> str:
        prompt = f"""You are a test engineer. Generate unit tests for this {language} code.

```{language}
{code}
```

Create comprehensive tests covering:
1. Happy path scenarios
2. Edge cases
3. Error conditions
4. Boundary values
5. Null/empty inputs

Use the appropriate testing framework for {language}."""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return response['message']['content']
    
    def full_review(self, code: str, language: str) -> dict:
        results = {
            "language": language,
            "lines_of_code": len(code.split('\n')),
            "bugs": self.analyze_bugs(code, language),
            "security": self.analyze_security(code, language),
            "style": self.analyze_style(code, language),
            "performance": self.analyze_performance(code, language),
            "maintainability": self.analyze_maintainability(code, language)
        }
        
        # Calculate overall score
        scores = []
        if 'security_score' in results['security']:
            scores.append(results['security']['security_score'])
        if 'style_score' in results['style']:
            scores.append(results['style']['style_score'])
        if 'performance_score' in results['performance']:
            scores.append(results['performance']['performance_score'])
        if 'maintainability_score' in results['maintainability']:
            scores.append(results['maintainability']['maintainability_score'])
        
        results['overall_score'] = sum(scores) / len(scores) if scores else 0
        self.review_history.append(results)
        return results
    
    def review_git_diff(self, diff: str) -> dict:
        prompt = f"""You are reviewing a git diff. Analyze these code changes.

```diff
{diff}
```

Identify:
1. Potential issues introduced by changes
2. Missing error handling
3. Breaking changes
4. Incomplete implementations
5. Security concerns in new code

Return JSON:
{{
    "issues": [
        {{
            "type": "bug/security/style",
            "severity": "high/medium/low",
            "description": "what's wrong",
            "line_in_diff": "+/- line reference",
            "suggestion": "how to fix"
        }}
    ],
    "approval_status": "approve/request_changes/comment",
    "summary": "review summary"
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_review_results(results: dict):
    console.print(Panel(
        f"[bold]Overall Score: {results.get('overall_score', 0):.1f}/100[/bold]\n"
        f"Language: {results.get('language', 'Unknown')} | Lines: {results.get('lines_of_code', 0)}",
        title="📊 Code Review Summary",
        border_style="blue"
    ))
    
    # Bugs
    if 'bugs' in results and 'bugs_found' in results['bugs']:
        table = Table(title="🐛 Bugs", show_header=True)
        table.add_column("Line", style="cyan", width=6)
        table.add_column("Severity", width=8)
        table.add_column("Type", width=15)
        table.add_column("Description", width=40)
        for bug in results['bugs']['bugs_found']:
            sev_color = {"high": "red", "medium": "yellow", "low": "green"}.get(bug.get('severity', ''), 'white')
            table.add_row(
                str(bug.get('line', '?')),
                f"[{sev_color}]{bug.get('severity', '?')}[/{sev_color}]",
                bug.get('type', '?'),
                bug.get('description', '?')[:40]
            )
        console.print(table)
    
    # Security
    if 'security' in results and 'vulnerabilities' in results['security']:
        table = Table(title="🔒 Security Vulnerabilities", show_header=True)
        table.add_column("Line", style="cyan", width=6)
        table.add_column("Severity", width=10)
        table.add_column("Type", width=20)
        table.add_column("CWE", width=10)
        for vuln in results['security']['vulnerabilities']:
            sev_color = {"critical": "red bold", "high": "red", "medium": "yellow", "low": "green"}.get(vuln.get('severity', ''), 'white')
            table.add_row(
                str(vuln.get('line', '?')),
                f"[{sev_color}]{vuln.get('severity', '?')}[/{sev_color}]",
                vuln.get('type', '?'),
                vuln.get('cwe', 'N/A')
            )
        console.print(table)
    
    # Performance
    if 'performance' in results and 'performance_issues' in results['performance']:
        table = Table(title="⚡ Performance Issues", show_header=True)
        table.add_column("Line", style="cyan", width=6)
        table.add_column("Impact", width=8)
        table.add_column("Issue", width=50)
        for perf in results['performance']['performance_issues']:
            table.add_row(
                str(perf.get('line', '?')),
                perf.get('impact', '?'),
                perf.get('issue', '?')[:50]
            )
        console.print(table)


def display_menu():
    table = Table(title="🔍 Code Review Automation", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Full Review", "Complete code analysis")
    table.add_row("2", "Bug Detection", "Find potential bugs")
    table.add_row("3", "Security Scan", "Check for vulnerabilities")
    table.add_row("4", "Style Check", "Review code style")
    table.add_row("5", "Performance", "Analyze performance issues")
    table.add_row("6", "Maintainability", "Check code maintainability")
    table.add_row("7", "Refactoring", "Get refactoring suggestions")
    table.add_row("8", "Generate Tests", "Create unit tests")
    table.add_row("9", "Review Diff", "Analyze git diff")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]🔍 Code Review Automation[/bold blue]\n"
        "[green]Llama-Powered Bug & Security Analyzer[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    reviewer = CodeReviewer()
    
    while True:
        display_menu()
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Happy coding! 💻[/yellow]")
            break
        
        # Get code input
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            source = Prompt.ask("Enter [cyan]file path[/cyan] or [cyan]paste[/cyan]", default="paste")
            
            if source.lower() == "paste":
                console.print("[dim]Paste code (end with 'EOF' on new line):[/dim]")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "EOF":
                        break
                    lines.append(line)
                code = "\n".join(lines)
                language = Prompt.ask("Language", default="python")
            else:
                code = reviewer.read_file(source)
                language = reviewer.detect_language(source)
                console.print(f"[green]Detected language: {language}[/green]")
            
            if code.startswith("Error"):
                console.print(f"[red]{code}[/red]")
                continue
        
        with console.status("[bold green]Analyzing code..."):
            if choice == "1":
                results = reviewer.full_review(code, language)
                display_review_results(results)
                
            elif choice == "2":
                results = reviewer.analyze_bugs(code, language)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="🐛 Bug Analysis"))
                
            elif choice == "3":
                results = reviewer.analyze_security(code, language)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="🔒 Security Analysis"))
                
            elif choice == "4":
                results = reviewer.analyze_style(code, language)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="📝 Style Analysis"))
                
            elif choice == "5":
                results = reviewer.analyze_performance(code, language)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="⚡ Performance Analysis"))
                
            elif choice == "6":
                results = reviewer.analyze_maintainability(code, language)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="🔧 Maintainability Analysis"))
                
            elif choice == "7":
                refactored = reviewer.suggest_refactoring(code, language)
                console.print(Panel(Markdown(refactored), title="✨ Refactoring Suggestions"))
                
            elif choice == "8":
                tests = reviewer.generate_tests(code, language)
                console.print(Panel(Markdown(tests), title="🧪 Generated Tests"))
                
            elif choice == "9":
                console.print("[dim]Paste git diff (end with 'EOF' on new line):[/dim]")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "EOF":
                        break
                    lines.append(line)
                diff = "\n".join(lines)
                results = reviewer.review_git_diff(diff)
                console.print(Panel(Markdown(json.dumps(results, indent=2)), title="📋 Diff Review"))
        
        console.print("\n" + "="*50)


if __name__ == "__main__":
    main()
