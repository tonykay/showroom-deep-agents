---
name: escalation
description: Procedures for escalating incidents based on severity, impact, and time-to-resolution thresholds.
---

# Escalation Skill

## Escalation Triggers

**Immediate Escalation** (page on-call lead):
- Customer data at risk
- Security breach suspected
- Multiple services down simultaneously
- Revenue-impacting outage exceeding 15 minutes

**Standard Escalation** (notify team channel):
- Root cause unclear after 30 minutes of investigation
- Remediation requires high-risk actions
- Cross-team coordination needed
- Incident affecting more than 10% of users

## Escalation Paths

1. **On-call SRE Lead**: First escalation for technical decisions
2. **Engineering Manager**: For deployment/rollback approvals
3. **VP Engineering**: For customer-impacting decisions
4. **Incident Commander**: For multi-team coordination

## Communication Template

When escalating, provide:
- Incident summary (1-2 sentences)
- Current impact (users affected, services down)
- Actions taken so far
- Reason for escalation
- Recommended next steps
