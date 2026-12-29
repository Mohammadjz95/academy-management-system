
import argparse
# import threading
import uvicorn

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database import init_db
from app.api import router
from desktop.dashboard import run_dashboard


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Academy Management System",
    description="A system for managing students, teachers, courses, enrollments and "
                "payments.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(
    router,
    prefix="/api/v1",
    tags=["Academy Management"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Academy Management System",
        "status": "running"
    }


def run_api():
    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mode",
        choices=["api", "desktop"],
        default="api"
    )
    args = parser.parse_args()

    if args.mode == "desktop":
        run_dashboard()
    else:
        run_api()
