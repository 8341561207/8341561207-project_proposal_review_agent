
from database.database import engine, Base
from database.models import Review,ChatMessage

# Create all tables defined by our models
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")


