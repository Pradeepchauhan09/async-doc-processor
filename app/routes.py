from fastapi import APIRouter, UploadFile, File
from app.database import SessionLocal
from app.models import Job
from app.tasks import process_document

router = APIRouter()

@router.post("/jobs")
async def create_job(file: UploadFile = File(...)):
    db = SessionLocal()
    job = Job()
    db.add(job)
    db.commit()
    db.refresh(job)

    process_document.delay(job.id)

    db.close()
    return {"job_id": job.id, "status": "queued"}


@router.get("/jobs/{job_id}")
def get_job(job_id: str):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    db.close()

    if not job:
        return {"error": "Job not found"}

    return job


@router.get("/jobs")
def list_jobs():
    db = SessionLocal()
    jobs = db.query(Job).all()
    db.close()
    return jobs
