import os
import uuid
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:////data/urls.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class URLDB(Base):
    __tablename__ = "urls"
    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String, unique=True, index=True, nullable=False)
    original_url = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)

class URLCreate(BaseModel):
    url: HttpUrl

class URLInfo(BaseModel):
    short_code: str
    original_url: str
    short_url: str
    model_config = ConfigDict(from_attributes=True)

app = FastAPI(title="Short URL Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten", response_model=URLInfo, status_code=201)
def create_short_url(payload: URLCreate, db: Session = Depends(get_db)):
    short_code = uuid.uuid4().hex[:6]
    db_url = URLDB(short_code=short_code, original_url=str(payload.url))
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return URLInfo(
        short_code=db_url.short_code,
        original_url=db_url.original_url,
        short_url=f"http://localhost:8001/{db_url.short_code}"
    )

@app.get("/info/{short_code}", response_model=URLInfo)
def get_url_info(short_code: str, db: Session = Depends(get_db)):
    db_url = db.query(URLDB).filter(URLDB.short_code == short_code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return URLInfo(
        short_code=db_url.short_code,
        original_url=db_url.original_url,
        short_url=f"http://localhost:8001/{db_url.short_code}"
    )

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    db_url = db.query(URLDB).filter(URLDB.short_code == short_code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=db_url.original_url, status_code=307)