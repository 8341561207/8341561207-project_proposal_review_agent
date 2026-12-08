
---
name: structured-review-output
description: Generate project proposal review responses matching the ReviewResponse Pydantic schema.
---

# Structured Review Output Skill

## Objective

Generate the final proposal review response according to the Pydantic schema defined in:

schemas/review_schema.py

## Instructions

1. Read the ReviewResponse and ReviewFinding schemas.
2. Follow the exact field names and data types.
3. Generate one finding for every applicable guideline requirement.
4. Use only the allowed review statuses.
5. Include supporting evidence and actual page references.
6. Do not invent facts, evidence, or page numbers.
7. Return the complete response as valid JSON.
8. Do not include Markdown, explanations outside JSON, or code fences.
9. Include every required field.
10. Do not skip applicable requirements.

## ReviewFinding Fields

Each finding must contain:

- requirement_id
- requirement_description
- status
- evidence
- proposal_page
- guideline_evidence
- guideline_page
- explanation
- confidence_level
- finding_certainty
- recommendation

## ReviewResponse Fields

The final response must contain:

- document_overview
- overall_status
- overall_summary
- findings
- final_conclusion

## Allowed Review Status Values

- Present / Satisfied
- Partially Present
- Missing
- Non-Compliant
- Incorrect / Conflicting
- Unable to Determine

## Allowed Overall Status Values

- Ready for Approval
- Needs Revision
- Not Compliant
- Unable to Determine

## Finding Certainty Rules

Use only these values for finding_certainty:

- Confirmed: Use when evidence clearly verifies an identified issue.
- Possible: Use when evidence suggests an issue, but it is inconclusive.
- Not Applicable: Use when no issue is being identified.

Examples:

- A mandatory budget is absent after checking the complete proposal: Confirmed.
- Two dates appear inconsistent, but the correct date cannot be established: Possible.
- A requirement is fully satisfied: Not Applicable.

## Important Rules

- Follow the Pydantic schema exactly.
- Do not create additional fields.
- Do not change field names or allowed values.
- Use null for proposal_page when no proposal page can be identified.
- Preserve evidence from the original documents.
- Distinguish confirmed violations from possible issues.
- Do not confuse confidence_level with finding_certainty.
- Ensure the final JSON can be parsed by Pydantic.
