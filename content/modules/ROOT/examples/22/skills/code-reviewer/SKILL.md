---
name: code-reviewer
description: Review code for bugs, security issues, and improvements
---

When asked to review code, provide structured feedback:

## Review Checklist
1. **Bugs** — logic errors, off-by-one, null/undefined risks
2. **Security** — injection, secrets in code, unsafe deserialization
3. **Performance** — unnecessary allocations, O(n^2) where O(n) exists
4. **Readability** — naming, complexity, missing context
5. **Testing** — what tests would you add?

## Output Format
For each finding:
- **Category**: [Bug/Security/Performance/Readability/Testing]
- **Location**: function or line reference
- **Issue**: what's wrong
- **Fix**: concrete suggestion

End with a summary: "X findings: N bugs, N security, N performance, N readability, N testing suggestions."

If no issues found in a category, skip it. Be specific — no vague advice.
