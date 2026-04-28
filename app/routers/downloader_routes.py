from fastapi import APIRouter, Depends, BackgroundTasks
from ..models import User, DownloadJob
from ..auth import get_current_user
from ..database import get_db
from sqlalchemy.orm import Session
from ..services import downloader_service

router = APIRouter()

@router.post("/")
def fetch_download_info(url: str, background_tasks: BackgroundTasks, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    try:
        info = downloader_service.process_download(url)
        job = DownloadJob(user_id=user.id, url=url, title=info["title"], thumbnail=info["thumbnail"], status="processing")
        db.add(job); db.commit()
        # background_tasks.add_task(downloader_service.process_download, url) # Uncomment for actual download
        return info
    except Exception as e:
        raise HTTPException(400, detail=str(e))