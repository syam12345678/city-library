import asyncpg
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request   # 👈 ADD Request
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


# 🔥 Lifespan (startup + shutdown)
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pool = await asyncpg.create_pool(
        DATABASE_URL,
        min_size=2,
        max_size=10
    )
    print("✅ Database connected")

    yield  # 🚀 App runs here

    await app.state.pool.close()
    print("❌ Database disconnected")


# 🔥 Dependency (used in routers)
async def get_db(request : Request):
    async with request.app.state.pool.acquire() as conn:
        yield conn