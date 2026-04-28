import sqlalchemy as sa
from sqlalchemy import orm
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    email = sa.Column(sa.String, unique=True, index=True)
    hashed_password = sa.Column(sa.String)
    is_admin = sa.Column(sa.Boolean, default=False)
    favorites = orm.relationship("FavoriteRadio", back_populates="user")

class RadioStation(Base):
    __tablename__ = "radios"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    stationuuid = sa.Column(sa.String, unique=True, index=True)
    name = sa.Column(sa.String)
    url = sa.Column(sa.String)
    country = sa.Column(sa.String, default="Tunisia")
    genre = sa.Column(sa.String)
    favicon = sa.Column(sa.String, nullable=True)

class FavoriteRadio(Base):
    __tablename__ = "favorites"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    user_id = sa.Column(sa.Integer, sa.ForeignKey("users.id"))
    radio_id = sa.Column(sa.Integer, sa.ForeignKey("radios.id"))
    user = orm.relationship("User", back_populates="favorites")

class NewsArticle(Base):
    __tablename__ = "news"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    title = sa.Column(sa.String)
    content = sa.Column(sa.Text) # Rich HTML stored here
    category = sa.Column(sa.String)
    image_url = sa.Column(sa.String, nullable=True)
    meta_title = sa.Column(sa.String, nullable=True)
    meta_description = sa.Column(sa.String, nullable=True)
    is_trending = sa.Column(sa.Boolean, default=False)
    created_at = sa.Column(sa.DateTime, server_default=sa.func.now())

class DownloadJob(Base):
    __tablename__ = "downloads"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    user_id = sa.Column(sa.Integer, sa.ForeignKey("users.id"))
    url = sa.Column(sa.String)
    status = sa.Column(sa.String, default="pending") # pending, processing, done, error
    file_path = sa.Column(sa.String, nullable=True)
    thumbnail = sa.Column(sa.String, nullable=True)
    title = sa.Column(sa.String, nullable=True)

class TranscriptionJob(Base):
    __tablename__ = "transcriptions"
    id = sa.Column(sa.Integer, primary_key=True, index=True)
    user_id = sa.Column(sa.Integer, sa.ForeignKey("users.id"))
    file_path = sa.Column(sa.String)
    language = sa.Column(sa.String, default="en")
    status = sa.Column(sa.String, default="pending")
    transcript_text = sa.Column(sa.Text, nullable=True)