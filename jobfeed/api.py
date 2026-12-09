"""FastAPI endpoint for the job feed."""

import uvicorn
from fastapi import FastAPI

from .feed import load, search

JOBS = load("../data/jobs.json")
app = FastAPI(title="Job Feed")


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    """Find fresher listings by city and job title, newest first."""
    return search(JOBS, city=city, role_contains=q)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
