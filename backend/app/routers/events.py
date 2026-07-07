from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session as DBSession
from app.db import get_db, Event as EventModel
from app.schemas import EventCreate, EventResponse
from typing import List, Optional
import uuid

router = APIRouter(prefix="/events", tags=["events"])

# Accept a list of events to support batch logging from frontend
@router.post("", response_model=List[EventResponse])
def create_events(events: List[EventCreate], db: DBSession = Depends(get_db)):
    db_events = []
    for event in events:
        db_event = EventModel(
            id=str(uuid.uuid4()),
            session_id=event.session_id,
            seq=event.seq,
            timestamp=event.timestamp,
            tier=event.tier.value,
            component=event.component,
            event_name=event.event_name,
            target_id=event.target_id,
            content=event.content,
            payload=event.payload
        )
        db_events.append(db_event)
    
    db.add_all(db_events)
    db.commit()
    for e in db_events:
        db.refresh(e)
    return db_events

@router.get("", response_model=List[EventResponse])
def get_events(
    session_id: str,
    tier: Optional[str] = None,
    component: Optional[str] = None,
    target_id: Optional[str] = None,
    db: DBSession = Depends(get_db)
):
    query = db.query(EventModel).filter(EventModel.session_id == session_id)
    if tier:
        query = query.filter(EventModel.tier == tier)
    if component:
        query = query.filter(EventModel.component == component)
    if target_id:
        query = query.filter(EventModel.target_id == target_id)
    
    return query.order_by(EventModel.seq.asc()).all()
