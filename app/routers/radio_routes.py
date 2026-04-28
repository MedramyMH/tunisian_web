from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import RadioStation, FavoriteRadio, User
from ..auth import get_current_user
from ..services import radio_service

router = APIRouter()

@router.get("/tunisia")
async def get_tunisian_radios(db: Session = Depends(get_db)):
    # In prod: check DB cache first, if empty fetch from API and save to DB
    radios = await radio_service.fetch_tunisian_radios()
    return radios

@router.post("/{station_id}/favorite")
def toggle_favorite(station_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    # Simplified: expects station_id to be the unique UUID from RadioBrowser
    fav = db.query(FavoriteRadio).filter(FavoriteRadio.user_id == user.id, FavoriteRadio.radio_id == station_id).first()
    if fav:
        db.delete(fav); db.commit()
        return {"status": "removed"}
    db.add(FavoriteRadio(user_id=user.id, radio_id=station_id))
    db.commit()
    return {"status": "added"}