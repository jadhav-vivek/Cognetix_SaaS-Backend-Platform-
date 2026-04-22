from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.dependencies import get_db

router = APIRouter()

@router.post('/register')
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    return {'message': 'User created'}

@router.get('/users')
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
