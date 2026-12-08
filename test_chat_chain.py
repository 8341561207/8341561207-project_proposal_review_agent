from chat.chat_chain import get_chat_response
from database.crud import get_chat_history

# Sample document context
guidelines_text = """
REQ-05: Proposals must include security,
measurable performance and availability targets.
"""

proposal_text = """
The portal should be secure and easy to use.
It should load quickly and be available during working hours.
"""

review_result = """
REQ-05 was marked Partially Present.
Measurable performance and availability targets are missing.
"""

# Retrieve previous messages from PostgreSQL
chat_history = get_chat_history(review_id=5)

# Ask a question
question = "Why was REQ-05 marked Partially Present?"

answer = get_chat_response(
    question=question,
    guidelines_text=guidelines_text,
    proposal_text=proposal_text,
    review_result=review_result,
    chat_history=chat_history
)

print("\nAI RESPONSE:")
print(answer)