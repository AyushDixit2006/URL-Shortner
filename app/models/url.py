from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class URL(Base):
    __tablename__= "urls" # Database table name is 'urls'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True  # This will create id in integer form as a primary key automatically.
    )


    original_url: Mapped[str] = mapped_column(
        Text,
        nullable=False   #This stores the actual long URL.
    )

    short_code: Mapped[str] = mapped_column(
        String(10),
        unique=True,
        nullable=False,       
        index=True          #This will create the shortened unique code for long URLS stored in database.
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False              #This records time when the shortened URL was created.
    )

    click_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False              # Every time somebody accesses the short URL, we'll count and increment it.
    )