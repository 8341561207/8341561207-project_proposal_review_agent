
---
name: requirement-extraction
description: Extract mandatory and optional requirements from organizational guidelines PDFs. Use when identifying rules, budget limits, deadlines, required sections, formatting conditions and compliance criteria.
---

# Requirement Extraction Skill

## Objective

Analyze the supplied organizational guidelines and
convert them into a structured requirement checklist.

## Instructions

1. Read the complete guidelines content.
2. Identify mandatory requirements.
3. Identify optional requirements.
4. Extract budget limits and financial conditions.
5. Extract deadlines and timeline requirements.
6. Identify mandatory proposal sections.
7. Identify formatting and documentation rules.
8. Identify eligibility and approval conditions.
9. Preserve the original meaning of every requirement.

## Output Structure

For each requirement, provide:

- Requirement ID
- Requirement description
- Requirement category
- Mandatory or optional
- Applicable condition
- Source page number
- Original guideline evidence

## Guardrails

- Never invent requirements.
- Do not change numerical limits.
- Do not interpret optional requirements as mandatory.
- Preserve the exact meaning of the guidelines.
- If a condition is unclear, mark it as unclear.
