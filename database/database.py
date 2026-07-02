from datetime import datetime

from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
)

# Database connection
engine = create_engine("sqlite:///database/complaints.db", echo=False)

metadata = MetaData()


# -----------------------------
# Table definition
# -----------------------------
complaints = Table(
    "complaints",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("text", String, nullable=False),
    Column("severity", String),
    Column("category", String),
    Column("resolved", Boolean, default=False),
    Column("created_at", DateTime, default=datetime.utcnow),
)

metadata.create_all(engine)


# -----------------------------
# Insert complaint
# -----------------------------
def save_complaint(data: dict):
    allowed_keys = {"text", "severity", "category", "resolved"}
    clean_data = {k: v for k, v in data.items() if k in allowed_keys}

    with engine.begin() as conn:
        conn.execute(complaints.insert(), clean_data)


# -----------------------------
# Fetch all complaints
# -----------------------------
def get_all():
    with engine.connect() as conn:
        result = conn.execute(complaints.select())
        return result.mappings().all()


# -----------------------------
# Filter by severity
# -----------------------------
def get_by_severity(severity: str):
    with engine.connect() as conn:
        result = conn.execute(
            complaints.select().where(
                complaints.c.severity == severity
            )
        )
        return result.mappings().all()


# -----------------------------
# Mark complaint as resolved
# -----------------------------
def mark_resolved(complaint_id: int):
    with engine.begin() as conn:
        conn.execute(
            complaints.update()
            .where(complaints.c.id == complaint_id)
            .values(resolved=True)
        )