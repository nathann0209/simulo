from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as DBSession
from app.db import get_db, Session as SessionModel
from app.schemas import SessionCreate, SessionResponse, SessionStatusEnum
import uuid
import time

router = APIRouter(prefix="/sessions", tags=["sessions"])

@router.post("", response_model=SessionResponse)
def create_session(session: SessionCreate, db: DBSession = Depends(get_db)):
    db_session = SessionModel(
        id=str(uuid.uuid4()),
        candidate_id=session.candidate_id,
        scenario_id=session.scenario_id,
        started_at=int(time.time() * 1000),
        status=SessionStatusEnum.in_progress.value
    )
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

@router.get("/{session_id}", response_model=SessionResponse)
def get_session(session_id: str, db: DBSession = Depends(get_db)):
    session = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.post("/{session_id}/end", response_model=SessionResponse)
def end_session(session_id: str, db: DBSession = Depends(get_db)):
    session = db.query(SessionModel).filter(SessionModel.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    if session.status != SessionStatusEnum.in_progress.value:
         raise HTTPException(status_code=400, detail="Session already ended")
    
    session.ended_at = int(time.time() * 1000)
    session.status = SessionStatusEnum.completed.value
    db.commit()
    db.refresh(session)
    return session
