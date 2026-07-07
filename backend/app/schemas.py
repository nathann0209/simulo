from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from enum import Enum

class TierEnum(str, Enum):
    STATE = "STATE"
    ACTION = "ACTION"
    SYSTEM = "SYSTEM"

class SessionStatusEnum(str, Enum):
    in_progress = "in_progress"
    completed = "completed"
    abandoned = "abandoned"

class SessionCreate(BaseModel):
    candidate_id: str
    scenario_id: str

class SessionResponse(BaseModel):
    id: str
    candidate_id: str
    scenario_id: str
    started_at: int
    ended_at: Optional[int] = None
    status: SessionStatusEnum

    class Config:
        from_attributes = True

class EventCreate(BaseModel):
    session_id: str
    seq: int
    timestamp: int
    tier: TierEnum
    component: str
    event_name: str
    target_id: Optional[str] = None
    content: Optional[str] = None
    payload: Optional[Dict[str, Any]] = None

class EventResponse(EventCreate):
    id: str

    class Config:
        from_attributes = True
