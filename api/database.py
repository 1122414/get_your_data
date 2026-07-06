from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Text, Boolean, ForeignKey, JSON
from sqlalchemy.orm import declarative_base, sessionmaker, Session, relationship
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:////Users/geminchen/My-Item/get_your_data/data/get_your_data.db")
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Goal(Base):
    __tablename__ = "goals"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    strong_keywords = Column(Text)
    weak_keywords = Column(Text)
    exclude_keywords = Column(Text)
    must_have_rules = Column(Text)
    boost_rules = Column(Text)
    penalty_rules = Column(Text)
    top_count = Column(Integer, default=3)
    candidate_count = Column(Integer, default=10)
    min_score = Column(Integer, default=55)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    cards = relationship("IntelligenceCard", back_populates="goal")
    jobs = relationship("JobLog", back_populates="goal")


class Source(Base):
    __tablename__ = "sources"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    url = Column(String, nullable=False)
    enabled = Column(Boolean, default=True)
    frequency = Column(String, default="daily")
    max_items = Column(Integer, default=20)
    trust_weight = Column(Float, default=1.0)
    retry_count = Column(Integer, default=3)
    note = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    raw_items = relationship("RawItem", back_populates="source")


class RawItem(Base):
    __tablename__ = "raw_items"
    id = Column(String, primary_key=True)
    source_id = Column(String, ForeignKey("sources.id"))
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)
    source_type = Column(String)
    published_at = Column(DateTime)
    authors = Column(Text)
    abstract = Column(Text)
    raw_text = Column(Text)
    content_hash = Column(String)
    extra_metadata = Column(JSON, default=dict)
    collected_at = Column(DateTime, default=datetime.utcnow)

    source = relationship("Source", back_populates="raw_items")
    card = relationship("IntelligenceCard", back_populates="raw_item", uselist=False)


class IntelligenceCard(Base):
    __tablename__ = "intelligence_cards"
    id = Column(String, primary_key=True)
    goal_id = Column(String, ForeignKey("goals.id"))
    raw_item_id = Column(String, ForeignKey("raw_items.id"), unique=True)
    date = Column(String, nullable=False)
    title = Column(String, nullable=False)
    source_name = Column(String)
    source_url = Column(String)
    source_type = Column(String)
    summary = Column(Text)
    core_points = Column(Text)
    why_important = Column(Text)
    relation_to_goal = Column(Text)
    reusable_ideas = Column(Text)
    uncertainties = Column(Text)
    action_suggestion = Column(String)
    relevance_score = Column(Integer, default=0)
    quality_score = Column(Integer, default=0)
    novelty_score = Column(Integer, default=0)
    final_score = Column(Integer, default=0)
    tags = Column(Text)
    status = Column(String, default="candidate")
    selection_reason = Column(Text)
    filter_reason = Column(Text)
    user_state = Column(String, default="unread")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    goal = relationship("Goal", back_populates="cards")
    raw_item = relationship("RawItem", back_populates="card")


class JobLog(Base):
    __tablename__ = "job_logs"
    id = Column(String, primary_key=True)
    job_type = Column(String, default="daily_collect")
    goal_id = Column(String, ForeignKey("goals.id"))
    status = Column(String, default="running")
    started_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime)
    collected_count = Column(Integer, default=0)
    deduped_count = Column(Integer, default=0)
    filtered_count = Column(Integer, default=0)
    card_count = Column(Integer, default=0)
    candidate_count = Column(Integer, default=0)
    error_message = Column(Text)
    details = Column(Text)

    goal = relationship("Goal", back_populates="jobs")
