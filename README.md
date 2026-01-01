# 🔍 Code Review Automation

**Llama-Powered Bug & Security Analyzer**

Author: Pranay M

## Overview

An AI-powered code review tool that identifies bugs, security vulnerabilities, style issues, and performance problems in your code using Llama.

## Features

- **Bug Detection**: Logic errors, null pointers, race conditions, resource leaks
- **Security Analysis**: SQL injection, XSS, CSRF, hardcoded secrets, CWE mappings
- **Style Check**: Naming conventions, formatting, DRY violations
- **Performance Analysis**: Time complexity, memory issues, N+1 queries
- **Maintainability**: SOLID principles, coupling, cohesion
- **Auto Refactoring**: Intelligent code improvement suggestions
- **Test Generation**: Automatic unit test creation
- **Git Diff Review**: Analyze pull request changes

## Supported Languages

Python, JavaScript, TypeScript, Java, C++, C, C#, Go, Rust, Ruby, PHP, Swift, Kotlin, Scala

## Installation

```bash
ollama pull llama3.2
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Example

```python
from main import CodeReviewer

reviewer = CodeReviewer()

code = '''
def process_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)
'''

# Full review
results = reviewer.full_review(code, "python")

# Security scan only
security = reviewer.analyze_security(code, "python")
print(security['vulnerabilities'])  # SQL Injection detected!
```

## Output Example

```
📊 Code Review Summary
Overall Score: 65/100
Language: python | Lines: 4

🔒 Security Vulnerabilities
Line  Severity  Type            CWE
10    critical  SQL Injection   CWE-89
```

## License

MIT License
