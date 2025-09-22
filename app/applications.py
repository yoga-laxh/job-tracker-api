from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from . import models, schemas, db

router = APIRouter(prefix="/applications", tags=["applications"])

def get_db():
    db_session = db.SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()

@router.post("/")
def create_application(app: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    new_app = models.Application(**app.dict())
    db.add(new_app)
    db.commit()
    db.refresh(new_app)
    return new_app

@router.get("/")
def get_applications(db: Session = Depends(get_db)):
    return db.query(models.Application).all()
