from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models
from app.dependencies import get_db

router = APIRouter()

@router.put('/upgrade/{user_id}')
def upgrade_plan(user_id: int, plan: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(id=user_id).first()
    user.plan = plan
    db.commit()
    return {'message': f'Upgraded to {plan}'}
