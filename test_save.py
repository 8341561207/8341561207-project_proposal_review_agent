
from database.crud import save_review
from schemas.review_schema import ReviewResponse

# Create sample validated review data
sample_review = ReviewResponse(
    document_overview="Sample project proposal",
    overall_status="Needs Revision",
    overall_summary="Some requirements are missing.",
    findings=[],
    final_conclusion="Proposal needs improvement."
)

# Save into PostgreSQL
saved_review = save_review(
    guideline_filename="guidelines.pdf",
    proposal_filename="proposal.pdf",
    review_response=sample_review
)

print("Review saved successfully!")
print("Generated Review ID:", saved_review.id)
print("Overall Status:", saved_review.overall_status)
