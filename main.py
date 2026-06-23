import logging
import os
import uuid
from typing import Any, Dict, Optional

from dotenv import load_dotenv
from fastapi import BackgroundTasks, FastAPI
from pydantic import BaseModel, validator
from contextlib import asynccontextmanager

from agent_graph import run_devops_workflow
from database import create_db_and_tables

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s"
)
logger = logging.getLogger("devops-os")

ALLOWED_TRIGGERS = {
    "pr_opened",
    "ci_failed",
    "scheduled_infra",
    "pagerduty",
    "pr_merged",
    "scheduled_security",
    "manual"
}

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(
    title="DevOps OS - AI Engineer API",
    description="Autonomous DevOps orchestration API for PR review, CI monitoring, incident response, infra cost optimization, documentation, and security auditing.",
    version="1.0.0",
    lifespan=lifespan,
)

class EventPayload(BaseModel):
    trigger_type: str
    repo: Optional[str] = None
    branch: Optional[str] = None
    commit_sha: Optional[str] = None
    payload: Optional[Dict[str, Any]] = {}

    @validator("trigger_type")
    def validate_trigger_type(cls, value: str) -> str:
        if value not in ALLOWED_TRIGGERS:
            raise ValueError(f"trigger_type must be one of {sorted(ALLOWED_TRIGGERS)}")
        return value

@app.get("/")
def read_root():
    return {"status": "operational", "service": "DevOps OS AI Engineer"}

@app.post("/webhook")
def receive_event(event: EventPayload, background_tasks: BackgroundTasks):
    event_id = str(uuid.uuid4())
    logger.info("%s Received %s event for %s", event_id, event.trigger_type, event.repo)

    background_tasks.add_task(run_devops_workflow, event_id, event.dict())

    return {
        "status": "accepted",
        "event_id": event_id,
        "trigger": event.trigger_type,
        "message": "Event queued for DevOpsOS orchestrator."
    }

if __name__ == "__main__":
    host = os.getenv("FASTAPI_HOST", "0.0.0.0")
    port = int(os.getenv("FASTAPI_PORT", 8000))
    logger.info("🚀 Starting DevOps OS API Services on %s:%d", host, port)
    import uvicorn
    uvicorn.run("main:app", host=host, port=port, reload=True)
