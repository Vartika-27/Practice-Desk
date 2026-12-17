import time
from app.db.session import SessionLocal
from app.services.worker import claim_job, process_job, recover_stale_jobs
def main():
    print("Practice Desk worker started; polling PostgreSQL for jobs...", flush=True)
    with SessionLocal() as db: recover_stale_jobs(db)
    while True:
        with SessionLocal() as db:
            job=claim_job(db)
            if job: process_job(db,job)
        if not job: time.sleep(1)
if __name__=="__main__": main()
