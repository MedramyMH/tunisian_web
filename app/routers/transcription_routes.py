from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from ..models import User, TranscriptionJob
from ..auth import get_current_user
from ..database import get_db
from sqlalchemy.orm import Session
from ..services import transcription_service
import os

router = APIRouter()

@router.post("/")
def transcribe_file(file: UploadFile = File(...), language: str = "en", db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    file_path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(file.file.read())
    
    job = TranscriptionJob(user_id=user.id, file_path=file_path, language=language, status="processing")
    db.add(job); db.commit(); db.refresh(job)
    
    try:
        text = transcription_service.transcribe_audio(file_path, language)
        job.transcript_text = text
        job.status = "done"
        db.commit()
        return {"job_id": job.id, "text": text}
    except Exception as e:
        job.status = "error"
        db.commit()
        raise HTTPException(400, detail=str(e))