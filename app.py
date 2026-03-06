from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from models import Song
from database import Base, engine, SessionLocal
from fastapi import Query

Base.metadata.create_all(bind=engine)

app = FastAPI()

# ✅ Modelo Pydantic para entrada
class SongCreate(BaseModel):
    title: str
    artist: str
    album: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Recebendo JSON via Pydantic
@app.post("/songs/")
def create_song(song: SongCreate, db: Session = Depends(get_db)):
    new_song = Song(title=song.title, artist=song.artist, album=song.album)
    db.add(new_song)
    db.commit()
    db.refresh(new_song)
    return new_song

@app.get("/songs/")
def read_songs(db: Session = Depends(get_db)):
    return db.query(Song).all()

@app.get("/songs/search")
def search_song_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    song = db.query(Song).filter(Song.title.ilike(f"%{title}%")).first()
    if not song:
        raise HTTPException(status_code=404, detail="Música não encontrada")
    return song

@app.delete("/songs/{song_id}")
def delete_song(song_id: int, db: Session = Depends(get_db)):
    song = db.query(Song).get(song_id)
    if not song:
        raise HTTPException(status_code=404, detail="Song not found")
    db.delete(song)
    db.commit()
    return {"detail": "Deleted"}

