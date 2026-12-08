from pydantic import BaseModel, Field, model_validator, field_validator
from typing import Literal

ReviewStatus = Literal[
    "Present / Satisfied",
    "Partially Present",
    "Missing",
    "Non-Compliant",
    "Incorrect / Conflicting",
    "Unable to Determine"
]


class ReviewFinding(BaseModel):

    requirement_id: str

    requirement_description: str

    status: ReviewStatus

    evidence: str = ""

    proposal_page: int | None =  Field(default=None, ge=1)

    guideline_evidence: str

    guideline_page: int= Field(ge=1)

    explanation: str

    confidence_level: Literal["High", "Medium", "Low"]

    finding_certainty: Literal[
    "Confirmed",
    "Possible",
    "Not Applicable"
    ]

    recommendation: str

    

    @field_validator("proposal_page", mode="before")
    @classmethod
    def empty_page_to_none(cls, value):
        if value == "":
            return None
        return value

    @model_validator(mode="after")
    def check_finding(self):

        if self.status not in [
            "Missing",
            "Unable to Determine"
        ]:

            if not self.evidence.strip():
                raise ValueError(
                    "Evidence is required for this status."
                )

            if self.proposal_page is None:
                raise ValueError(
                    "Proposal page is required for this status."
                )

        if not self.explanation.strip():
            raise ValueError("Explanation is required.")

        return self


class ReviewResponse(BaseModel):

    document_overview: str

    overall_status: Literal[
        "Ready for Approval",
        "Needs Revision",
        "Not Compliant",
        "Unable to Determine"
    ]

    overall_summary: str

    findings: list[ReviewFinding]

    final_conclusion: str