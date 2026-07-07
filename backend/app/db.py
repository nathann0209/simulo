from sqlalchemy import create_engine, Column, String, Integer, JSON, ForeignKey, Index
from sqlalchemy.orm import declarative_base, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./recruitment_sim.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Session(Base):
    __tablename__ = "sessions"
    id = Column(String, primary_key=True, index=True)
    candidate_id = Column(String, index=True)
    scenario_id = Column(String)
    started_at = Column(Integer)
    ended_at = Column(Integer, nullable=True)
    status = Column(String)

class Event(Base):
    __tablename__ = "events"
    id = Column(String, primary_key=True, index=True)
    session_id = Column(String, ForeignKey("sessions.id"), index=True)
    seq = Column(Integer, index=True)
    timestamp = Column(Integer)
    tier = Column(String, index=True)
    component = Column(String, index=True)
    event_name = Column(String)
    target_id = Column(String, index=True, nullable=True)
    content = Column(String, nullable=True)
    payload = Column(JSON, nullable=True)

# Composite indexes for fast scoring engine lookups
Index('idx_event_tier_component', Event.tier, Event.component)
Index('idx_event_session_seq', Event.session_id, Event.seq)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
