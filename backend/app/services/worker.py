from datetime import datetime, timezone, timedelta
from sqlalchemy import select, delete
from sqlalchemy.orm import Session
from app.models import ProcessingJob, Document, DocumentPage, DocumentChunk, ExtractedTableRow
from app.services.extraction import extract_document, chunks, detect_parent_section, extract_register_rows

def utcnow(): return datetime.now(timezone.utc)
def claim_job(db:Session):
    q=select(ProcessingJob).where(ProcessingJob.status=="queued",ProcessingJob.available_at<=utcnow()).order_by(ProcessingJob.available_at,ProcessingJob.created_at).with_for_update(skip_locked=True).limit(1)
    job=db.scalar(q)
    if not job:return None
    job.status="processing"; job.locked_at=utcnow(); job.attempts+=1; job.document.status="processing"; db.commit(); db.refresh(job); return job

def process_job(db:Session,job):
    doc=db.get(Document,job.document_id)
    try:
        if job.stage=="extraction":
            pages=extract_document(doc); db.execute(delete(DocumentPage).where(DocumentPage.document_id==doc.id)); db.execute(delete(ExtractedTableRow).where(ExtractedTableRow.document_id==doc.id))
            for n,text,method in pages:
                db.add(DocumentPage(firm_id=doc.firm_id,client_id=doc.client_id,document_id=doc.id,page_number=n,text=text,extraction_method=method))
                for r in extract_register_rows(text,n): db.add(ExtractedTableRow(firm_id=doc.firm_id,client_id=doc.client_id,document_id=doc.id,**r))
            doc.page_count=len(pages); doc.extraction_status="completed"; job.status="completed"
            db.add(ProcessingJob(firm_id=doc.firm_id,client_id=doc.client_id,document_id=doc.id,stage="indexing")); db.commit(); return
        db.execute(delete(DocumentChunk).where(DocumentChunk.document_id==doc.id)); idx=0
        for page in doc.pages:
            section=detect_parent_section(page.text)
            for content in chunks(page.text):
                local=detect_parent_section(content) or section
                db.add(DocumentChunk(firm_id=doc.firm_id,client_id=doc.client_id,document_id=doc.id,page_number=page.page_number,chunk_index=idx,content=content,parent_section=local)); idx+=1
        doc.indexing_status="completed"; doc.status="ready"; job.status="completed"; db.commit()
    except Exception as exc:
        db.rollback(); job=db.get(ProcessingJob,job.id); doc=db.get(Document,job.document_id); job.last_error=str(exc)[:2000]; doc.error_message=job.last_error
        if job.attempts<job.max_attempts: job.status="queued"; job.available_at=utcnow()+timedelta(seconds=min(60,2**job.attempts)); doc.status="queued"
        else: job.status="failed"; doc.status="failed"; doc.extraction_status="failed" if job.stage=="extraction" else doc.extraction_status; doc.indexing_status="failed" if job.stage=="indexing" else doc.indexing_status
        db.commit()

def recover_stale_jobs(db:Session,minutes=10):
    cutoff=utcnow()-timedelta(minutes=minutes); jobs=list(db.scalars(select(ProcessingJob).where(ProcessingJob.status=="processing",ProcessingJob.locked_at<cutoff)).all())
    for j in jobs: j.status="queued"; j.locked_at=None; j.available_at=utcnow(); j.document.status="queued"
    db.commit(); return len(jobs)
