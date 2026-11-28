from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base

SCHEMA = "wde"


class LvSites(Base):
    __tablename__ = "lv_sites"
    __table_args__ = {"schema": SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False)
    base_url = Column(String(4000), nullable=False)

    pages = relationship("LvTargetPages", back_populates="site", cascade="all, delete-orphan")


class LvTargetPages(Base):
    __tablename__ = "lv_target_pages"
    __table_args__ = {"schema": SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    site_id = Column(Integer, ForeignKey("wde.lv_sites.id"), nullable=False)
    name = Column(String(200), nullable=False)
    rubric_name = Column(String(200))
    relative_url = Column(String(4000))
    css_selector = Column(String(2000))
    created_on = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    site = relationship("LvSites", back_populates="pages")
    extracted_contents = relationship("LvExtractedContent", back_populates="page", cascade="all, delete-orphan")


class LvExtractedContent(Base):
    __tablename__ = "lv_extracted_content"
    __table_args__ = {"schema": SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    page_id = Column(Integer, ForeignKey("wde.lv_target_pages.id"), nullable=False)
    url = Column(String(4000), nullable=False)
    title = Column(String(1000))
    content_text = Column(Text)
    extracted_on = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    page = relationship("LvTargetPages", back_populates="extracted_contents")
    chunks = relationship("LvContentChunks", back_populates="content", cascade="all, delete-orphan")


class LvContentChunks(Base):
    __tablename__ = "lv_content_chunks"
    __table_args__ = {"schema": SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    content_id = Column(
        Integer,
        ForeignKey("wde.lv_extracted_content.id", ondelete="CASCADE"),
        nullable=False,
    )
    chunk_text = Column(Text, nullable=False)
    content_size_bytes = Column(Integer)
    # JSON string: [0.123, -0.456, ...]
    # Stored as TEXT so the project can run even when the PostgreSQL `pgvector`
    # extension is not installed.
    embedding = Column(Text)
    created_on = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    content = relationship("LvExtractedContent", back_populates="chunks")
