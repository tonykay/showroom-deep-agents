---
name: code-review
description: Reviews Python code with a security-first focus. Use when asked to review, audit, or check code quality.
---

# Security-Focused Code Review Skill

## Process
1. Read the code file(s) to review
2. Prioritize security issues:
   - **Critical**: SQL injection, command injection, path traversal
   - **High**: hardcoded secrets, weak crypto, authentication bypass
   - **Medium**: insecure defaults, missing input validation
   - **Low**: information disclosure, verbose errors
3. Include secondary checks for bugs and style
4. Write findings to a review file with CVSS-style severity ratings

## Output Format
Create a file called `security-review-{filename}.md` with:
- Executive summary highlighting critical issues
- Detailed findings table (CVSS score, line, vulnerability type, remediation)
- Security posture assessment (critical/needs improvement/acceptable)
