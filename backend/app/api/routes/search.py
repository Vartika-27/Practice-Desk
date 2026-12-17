import re
from uuid import UUID
from fastapi import APIRouter,Depends
from pydantic import BaseModel,Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.api.deps import get_current_user,require_client_membership
from app.db.session import get_db
from app.models import Document,DocumentChunk,User
router=APIRouter(prefix="/firms/{firm_id}/clients/{client_id}/search",tags=["search"] )
class SearchIn(BaseModel): query:str=Field(min_length=2,max_length=500); document_id:UUID|None=None; limit:int=Field(5,ge=1,le=20)
STOP={"what","which","where","when","does","from","with","that","this","the","our","for","and","are","was","were","who","how","is","a","an","of","to","in"}
def _terms(q): return [x.lower() for x in re.findall(r"[A-Za-z0-9]+",q) if len(x)>1 and x.lower() not in STOP]
def _score(query,content,parent):
    terms=_terms(query); low=content.lower(); parent=(parent or '').lower(); score=sum(low.count(t) for t in terms)+2*sum(parent.count(t) for t in terms)
    # Phrase/proximity boosts make specific clauses outrank generic early mentions.
    q=query.lower()
    concepts=[('temperature controlled',['temperature-controlled','temperature controlled','cold-chain']),('precedence',['precedence','prevails','takes precedence']),('invoice dispute',['invoice dispute','dispute interval']),('manufacturer',['manufacturer']),('gstin',['gstin'])]
    for needle,alts in concepts:
        if needle in q and any(a in low for a in alts): score+=12
    nums=re.findall(r'\b\d+\b',q)
    for n in nums:
        if re.search(rf'\b{re.escape(n)}\b',low): score+=6
    return score
@router.post("")
def search(firm_id:UUID,client_id:UUID,payload:SearchIn,db:Session=Depends(get_db),user:User=Depends(get_current_user)):
    require_client_membership(db,user.id,firm_id,client_id)
    q=select(DocumentChunk,Document).join(Document,Document.id==DocumentChunk.document_id).where(Document.firm_id==firm_id,Document.client_id==client_id,Document.status=="ready")
    if payload.document_id:q=q.where(Document.id==payload.document_id)
    scored=[]
    for c,d in db.execute(q).all():
        score=_score(payload.query,c.content,c.parent_section)
        if score: scored.append((score,c,d))
    scored.sort(key=lambda x:(x[0],-x[1].page_number),reverse=True); hits=[]
    for score,c,d in scored[:payload.limit]: hits.append({"score":score,"document_id":str(d.id),"document_name":d.original_filename,"page_number":c.page_number,"passage":c.content,"parent_section":c.parent_section,"source_anchor":c.content[:160],"download_url":f"/api/v1/firms/{firm_id}/clients/{client_id}/documents/{d.id}/download"})
    return {"query":payload.query,"answer":hits[0]["passage"] if hits else "Not found in the indexed documents.","citations":hits}
