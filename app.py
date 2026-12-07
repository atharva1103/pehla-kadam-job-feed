
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="Pehla Kadam Job Feed API",
    description="Search fresher jobs across Indian cities.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_PATH = Path(__file__).parent / "data" / "jobs.json"

@app.get("/")
def home():
    return {
        "message": "Pehla Kadam Job Feed API is running",
        "endpoint": "/jobs",
        "documentation": "/docs"
    }

@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    jobs = load(DATA_PATH)

    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )