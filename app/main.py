from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth_routes, radio_routes, news_routes, downloader_routes, transcription_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tunisia Media Platform API", version="1.0.0")

app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/api/auth", tags=["Auth"])
app.include_router(radio_routes.router, prefix="/api/radios", tags=["Radio"])
app.include_router(news_routes.router, prefix="/api/news", tags=["News"])
app.include_router(downloader_routes.router, prefix="/api/downloads", tags=["Downloader"])
app.include_router(transcription_routes.router, prefix="/api/transcriptions", tags=["Transcription"])

@app.get("/api/health")
def health_check():
    return {"status": "ok"}