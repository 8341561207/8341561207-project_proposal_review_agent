
---
name: proposal-review
description: Review employee project proposals against organizational requirements. Use for requirement comparison, missing details, partial compliance, inconsistencies, violations and evidence verification.
---

# Proposal Review and Verification Skill

## Objective

Compare the employee proposal against the
requirements extracted from the guidelines.

## Instructions

1. Examine every requirement.
2. Search the entire proposal for relevant information.
3. Check for equivalent information in other sections.
4. Identify satisfied requirements.
5. Identify partially satisfied requirements.
6. Identify missing requirements.
7. Identify incorrect or conflicting information.
8. Identify possible guideline violations.
9. Verify supporting evidence.
10. Include proposal page references.

## Allowed Statuses

- Present / Satisfied
- Partially Present
- Missing
- Non-Compliant
- Incorrect / Conflicting
- Unable to Determine

## Output Structure

For every finding provide:

- Requirement ID
- Requirement description
- Status
- Proposal evidence
- Proposal page number
- Guideline evidence
- Guideline page number
- Explanation
- Confidence level
- Recommendation

## Guardrails

- Never mark something missing without searching
  the entire proposal.
- Do not invent evidence.
- Do not invent page numbers.
- Separate confirmed violations from possible issues.
- Use Unable to Determine when evidence is insufficient.
- Do not confuse poor writing with non-compliance.

## Structured Output Handoff

- Complete the review of every applicable guideline requirement.
- Verify all supporting evidence before generating findings.
- Assign an individual finding to each applicable requirement.
- Preserve requirement IDs, evidence and page references.
- Follow the structured-review-output Skill when preparing the final response.
- Do not omit any applicable requirement.
