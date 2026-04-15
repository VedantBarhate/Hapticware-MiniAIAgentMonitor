from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth import get_current_user
from app.schemas import AgentRequest, AgentResponse
from app.utils.llm import call_groq
from app import models

router = APIRouter(prefix="/agent", tags=["agent"])

@router.post("/ask", response_model=AgentResponse)
def ask_agent(req: AgentRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    response_text = call_groq(req.prompt)
    log = models.AgentLog(user_id=user.id, prompt=req.prompt, response=response_text)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log
