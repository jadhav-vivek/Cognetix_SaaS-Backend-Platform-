from fastapi import FastAPI
from app import models
from app.database import engine
from app.routers import user, auth, subscription

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='SaaS Backend Platform')

app.include_router(user.router)
app.include_router(auth.router)
app.include_router(subscription.router)

@app.get('/')
def home():
    return {'message': 'SaaS Backend Running'}
