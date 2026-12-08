
from sqlalchemy import Column, Integer, String, DateTime, func, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB

from database.database import Base


class Review(Base):

    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)

    guideline_filename = Column(String, nullable=False)

    proposal_filename = Column(String, nullable=False)

    overall_status = Column(String, nullable=False)

    review_data = Column(JSONB, nullable=False)

    guidelines_text = Column(Text, nullable=False)
    
    proposal_text = Column(Text, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)

    review_id = Column(
        Integer,
        ForeignKey("reviews.id"),
        nullable=False
    )

    role = Column(String, nullable=False)
    content = Column(Text, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )    
