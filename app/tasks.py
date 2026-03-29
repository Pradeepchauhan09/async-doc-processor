import time
import random
from datetime import datetime
from app.worker import celery_app
from app.database import SessionLocal
from app.models import Job

@celery_app.task(bind=True, max_retries=3)
def process_document(self, job_id):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()

    try:
        job.status = "processing"
        job.started_at = datetime.utcnow()
        db.commit()

        time.sleep(random.randint(10, 20))

        job.status = "completed"
        job.completed_at = datetime.utcnow()
        job.result = {"message": "Processed successfully"}

        db.commit()

    except Exception as e:
        try:
            self.retry(exc=e, countdown=5)
        except:
            job.status = "failed"
            db.commit()

    finally:
        db.close()
