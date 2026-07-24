from fastapi import FastAPI

from database import Base,engine

from routers import auth
from routers import parking
from routers import entry
from routers import payment
from routers import report

Base.metadata.create_all(bind=engine)

app=FastAPI()

app.include_router(auth.router)
app.include_router(parking.router)
app.include_router(entry.router)
app.include_router(payment.router)
app.include_router(report.router)