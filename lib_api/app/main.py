from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import books, members, loans, stats


app = FastAPI(title="City Library API",version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(books.router, prefix="/api/v1" ,tags=["Books"])
app.include_router(members.router, prefix="/api/v1", tags =["Members"])
app.include_router(loans.router, prefix="/api/v1" ,tags =["Loans"])
app.include_router(stats.router, prefix="/api/v1" ,tags =["Stats"])


@app.get("/healthz")
def health_check():
    return {"status": "ok"}