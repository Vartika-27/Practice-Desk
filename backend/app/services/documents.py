import hashlib, uuid
from pathlib import Path
from fastapi import HTTPException, UploadFile
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models import Document, ProcessingJob
ALLOWED={"application/pdf":".pdf","image/png":".png","image/jpeg":".jpg"}
SIGNATURES={"application/pdf":lambda b:b.startswith(b"%PDF-"),"image/png":lambda b:b.startswith(b"\x89PNG\r\n\x1a\n"),"image/jpeg":lambda b:b.startswith(b"\xff\xd8\xff")}

def validate_bytes(data:bytes, content_type:str|None):
    if not data: raise HTTPException(422,"Empty file")
    if len(data)>settings.max_upload_bytes: raise HTTPException(413,"File exceeds configured size limit")
    mime=(content_type or "").split(";")[0].lower()
    if mime not in ALLOWED or not SIGNATURES[mime](data): raise HTTPException(415,"Unsupported or mismatched file type")
    return mime

def store_upload(db:Session, firm_id, client_id, user_id, upload:UploadFile):
    data=upload.file.read(); mime=validate_bytes(data,upload.content_type); digest=hashlib.sha256(data).hexdigest()
    existing=db.scalar(select(Document).where(Document.firm_id==firm_id,Document.client_id==client_id,Document.sha256==digest))
    if existing: return existing, True
    if mime=="application/pdf":
        count=db.scalar(select(func.count()).select_from(Document).where(Document.client_id==client_id,Document.mime_type=="application/pdf")) or 0
        if count>=50: raise HTTPException(409,"Workspace PDF limit of 50 reached")
    key=f"{firm_id}/{client_id}/{uuid.uuid4().hex}{ALLOWED[mime]}"; path=Path(settings.storage_root)/key; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(data)
    doc=Document(firm_id=firm_id,client_id=client_id,uploaded_by_user_id=user_id,original_filename=(upload.filename or "upload")[:255],storage_key=key,mime_type=mime,size_bytes=len(data),sha256=digest)
    db.add(doc); db.flush(); db.add(ProcessingJob(firm_id=firm_id,client_id=client_id,document_id=doc.id,stage="extraction"))
    try: db.commit()
    except IntegrityError:
        db.rollback(); path.unlink(missing_ok=True); existing=db.scalar(select(Document).where(Document.firm_id==firm_id,Document.client_id==client_id,Document.sha256==digest)); return existing,True
    db.refresh(doc); return doc,False
