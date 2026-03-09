from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from pydantic import BaseModel
from fastapi import Query

from models import Song
from database import Base, engine, SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI()

# templates
templates = Jinja2Templates(directory="templates")

# arquivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")


# rota da página inicial
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# modelo pydantic
class SongCreate(BaseModel):
    title: str
    artist: str
    album: str


# conexão com banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# criar música
@app.post("/songs/")
def create_song(song: SongCreate, db: Session = Depends(get_db)):
    new_song = Song(
        title=song.title,
        artist=song.artist,
        album=song.album
    )
    db.add(new_song)
    db.commit()
    db.refresh(new_song)
    return new_song


# listar músicas
@app.get("/songs/")
def read_songs(db: Session = Depends(get_db)):
    return db.query(Song).all()


# buscar música
@app.get("/songs/search")
def search_song_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    song = db.query(Song).filter(Song.title.ilike(f"%{title}%")).first()

    if not song:
        raise HTTPException(status_code=404, detail="Música não encontrada")

    return song


# deletar música
@app.delete("/songs/{song_id}")
def delete_song(song_id: int, db: Session = Depends(get_db)):

    song = db.query(Song).get(song_id)

    if not song:
        raise HTTPException(status_code=404, detail="Song not found")

    db.delete(song)
    db.commit()

    return {"detail": "Deleted"}