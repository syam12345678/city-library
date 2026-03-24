from fastapi import FastAPI
from db import lifespan
from routers import doctors, reports

app = FastAPI(title="HiDoctor API", lifespan=lifespan)

app.include_router(doctors.router)
app.include_router(reports.router)

@app.get("/")
async def home():
    return {"message": "API running"}