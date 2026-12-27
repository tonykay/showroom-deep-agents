---
name: code-review
description: Reviews Python code for bugs, security issues, and style problems. Use when asked to review, audit, or check code quality.
---

# Code Review Skill

## Process
1. Read the code file(s) to review
2. Check for these categories of issues:
   - **Bugs**: logic errors, off-by-one, null/None handling
   - **Security**: injection, hardcoded secrets, unsafe eval/exec
   - **Style**: naming conventions, function length, complexity
   - **Performance**: unnecessary loops, missing caching opportunities
3. Write findings to a review file with severity ratings (critical/warning/info)

## Output Format
Create a file called `review-{filename}.md` with:
- Summary (1-2 sentences)
- Issues table (severity, line, description, suggestion)
- Overall assessment (approve / request changes)
