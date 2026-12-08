
from database.database import SessionLocal
from database.models import Review, ChatMessage


def save_review(
    guideline_filename,
    proposal_filename,
    review_response,
    guidelines_text,
    proposal_text
):
    db = SessionLocal()

    try:
        new_review = Review(
            guideline_filename=guideline_filename,
            proposal_filename=proposal_filename,
            overall_status=review_response.overall_status,
            review_data=review_response.model_dump(mode="json"),
            guidelines_text=guidelines_text,
            proposal_text=proposal_text
        )

        db.add(new_review)

        db.commit()

        db.refresh(new_review)

        return new_review

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_latest_review():
    db = SessionLocal()

    try:
        latest_review = (
            db.query(Review)
            .order_by(Review.created_at.desc())
            .first()
        )

        return latest_review

    finally:
        db.close()


def save_chat_message(review_id, role, content):
    db = SessionLocal()

    try:
        message = ChatMessage(
            review_id=review_id,
            role=role,
            content=content
        )

        db.add(message)
        db.commit()
        db.refresh(message)

        return message

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_chat_history(review_id):
    db = SessionLocal()

    try:
        messages = (
            db.query(ChatMessage)
            .filter(ChatMessage.review_id == review_id)
            .order_by(ChatMessage.created_at.asc())
            .all()
        )

        return messages

    finally:
        db.close()