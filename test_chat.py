from database.crud import save_chat_message, get_chat_history

# Save employee message
save_chat_message(
    review_id=5,
    role="user",
    content="Why is REQ-05 partially present?"
)

# Save AI response
save_chat_message(
    review_id=5,
    role="assistant",
    content="The proposal does not provide measurable performance and availability targets."
)

# Retrieve conversation
messages = get_chat_history(review_id=5)

for message in messages:
    print(message.role, ":", message.content)