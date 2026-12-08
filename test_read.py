from database.crud import get_latest_review

review = get_latest_review()

if review:
    print("Latest Review ID:", review.id)
    print("Status:", review.overall_status)
    print("Proposal:", review.proposal_filename)
else:
    print("No reviews found.")