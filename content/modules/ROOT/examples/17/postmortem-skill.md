---
name: postmortem
description: Templates and procedures for writing blameless post-incident reviews with actionable follow-up items.
---

# Postmortem Skill

## Blameless Postmortem Template

### Incident Summary
- **Date/Time**: When the incident occurred
- **Duration**: Total time from detection to resolution
- **Severity**: Impact level (P1/P2/P3/P4)
- **Services Affected**: List of impacted services
- **Users Affected**: Estimated scope of impact

### Timeline
Document key events chronologically:
- Detection: How was the incident discovered?
- Response: When was the team engaged?
- Investigation: Key diagnostic steps taken
- Remediation: What fixed the issue?
- Recovery: When was normal service restored?

### Root Cause Analysis
- **What happened**: Technical description of the failure
- **Why it happened**: Contributing factors and conditions
- **Why it wasn't caught earlier**: Gaps in monitoring or testing

### Impact
- Customer-facing impact (error rates, downtime)
- Internal impact (team hours, opportunity cost)
- Financial impact (if applicable)

### Action Items
Each action item must have:
- **Description**: Specific, actionable task
- **Owner**: Named individual responsible
- **Priority**: P1 (this week) / P2 (this sprint) / P3 (this quarter)
- **Status**: Open / In Progress / Complete

### Lessons Learned
- What went well during the response?
- What could be improved?
- What was surprising or unexpected?

## Key Principles
- **Blameless**: Focus on systems and processes, not individuals
- **Actionable**: Every finding should map to a concrete action item
- **Timely**: Complete the postmortem within 5 business days
- **Shared**: Publish to the team for collective learning
