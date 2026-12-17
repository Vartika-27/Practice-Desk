from pathlib import Path
from uuid import UUID
from fastapi import APIRouter,Depends,File,HTTPException,UploadFile
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.api.deps import get_current_user,require_client_membership
from app.core.config import settings
from app.db.session import get_db
from app.models import Document,DocumentPage,ProcessingJob,User
from app.services.documents import store_upload
router=APIRouter(prefix="/firms/{firm_id}/clients/{client_id}/documents",tags=["documents"])
def owned(db,firm_id,client_id,document_id):
 d=db.scalar(select(Document).where(Document.id==document_id,Document.firm_id==firm_id,Document.client_id==client_id));
 if not d: raise HTTPException(404,"Document not found")
 return d
def view(d): return {"id":str(d.id),"name":d.original_filename,"mime_type":d.mime_type,"size_bytes":d.size_bytes,"sha256":d.sha256,"status":d.status,"extraction_status":d.extraction_status,"indexing_status":d.indexing_status,"page_count":d.page_count,"error":d.error_message}
@router.post("/upload",status_code=202)
def upload(firm_id:UUID,client_id:UUID,files:list[UploadFile]=File(...),db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); out=[]
 for f in files:
  d,duplicate=store_upload(db,firm_id,client_id,user.id,f); item=view(d); item["duplicate"]=duplicate; out.append(item)
 return {"documents":out}
@router.get("")
def list_documents(firm_id:UUID,client_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); return [view(d) for d in db.scalars(select(Document).where(Document.firm_id==firm_id,Document.client_id==client_id).order_by(Document.created_at.desc())).all()]
@router.get("/{document_id}")
def detail(firm_id:UUID,client_id:UUID,document_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); d=owned(db,firm_id,client_id,document_id); r=view(d); r["pages"]=[{"page_number":p.page_number,"text":p.text,"method":p.extraction_method} for p in d.pages]; return r
@router.get("/{document_id}/status")
def status(firm_id:UUID,client_id:UUID,document_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); d=owned(db,firm_id,client_id,document_id); r=view(d); r["jobs"]=[{"stage":j.stage,"status":j.status,"attempts":j.attempts,"last_error":j.last_error} for j in d.jobs]; return r
@router.get("/{document_id}/download")
def download(firm_id:UUID,client_id:UUID,document_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); d=owned(db,firm_id,client_id,document_id); return FileResponse(Path(settings.storage_root)/d.storage_key,media_type=d.mime_type,filename=d.original_filename)
@router.delete("/{document_id}",status_code=204)
def delete_document(firm_id:UUID,client_id:UUID,document_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 require_client_membership(db,user.id,firm_id,client_id); d=owned(db,firm_id,client_id,document_id); path=Path(settings.storage_root)/d.storage_key; db.delete(d); db.commit(); path.unlink(missing_ok=True)

@router.get("/{document_id}/table-rows")
def table_rows(firm_id:UUID,client_id:UUID,document_id:UUID,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
 from app.models import ExtractedTableRow
 require_client_membership(db,user.id,firm_id,client_id); owned(db,firm_id,client_id,document_id)
 rows=db.scalars(select(ExtractedTableRow).where(ExtractedTableRow.document_id==document_id,ExtractedTableRow.firm_id==firm_id,ExtractedTableRow.client_id==client_id).order_by(ExtractedTableRow.row_number)).all()
 return [{"row_number":r.row_number,"page_number":r.page_number,"section":r.section,"raw_text":r.raw_text} for r in rows]
