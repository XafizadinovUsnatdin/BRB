from sqlalchemy import text
from app.database import Base, engine
from app.models.tables import *  # noqa: F401,F403

with engine.begin() as conn:
    conn.execute(text("CREATE SCHEMA IF NOT EXISTS wde"))

Base.metadata.create_all(bind=engine)
print("Tables created successfully.")
