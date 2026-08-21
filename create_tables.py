from app.database.base import Base
from app.database.connection import engine
from app.models.url import URL


Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")