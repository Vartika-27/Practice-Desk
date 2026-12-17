from io import BytesIO
from app.models import DocumentPage, DocumentChunk

def auth(t): return {"Authorization":f"Bearer {t}"}
def setup(client,email="docs@example.com"):
 r=client.post('/api/v1/auth/register',json={'email':email,'full_name':'Docs User','password':'a-strong-test-password'}).json(); h=auth(r['access_token']); f=client.post('/api/v1/firms',json={'name':'Docs Firm'},headers=h).json()['firm']; c=client.post(f"/api/v1/firms/{f['id']}/clients",json={'name':'Juniper'},headers=h).json(); return h,f['id'],c['id']

def test_upload_dedup_and_scope(client,tmp_path,monkeypatch):
 from app.core.config import settings
 monkeypatch.setattr(settings,'storage_root',str(tmp_path))
 h,f,c=setup(client); pdf=b'%PDF-1.4\nminimal-test-bytes'
 a=client.post(f'/api/v1/firms/{f}/clients/{c}/documents/upload',headers=h,files=[('files',('a.pdf',pdf,'application/pdf'))]); assert a.status_code==202,a.text; assert a.json()['documents'][0]['duplicate'] is False
 b=client.post(f'/api/v1/firms/{f}/clients/{c}/documents/upload',headers=h,files=[('files',('renamed.pdf',pdf,'application/pdf'))]); assert b.status_code==202; assert b.json()['documents'][0]['duplicate'] is True
 assert len(client.get(f'/api/v1/firms/{f}/clients/{c}/documents',headers=h).json())==1

def test_reject_mime_mismatch(client,tmp_path,monkeypatch):
 from app.core.config import settings
 monkeypatch.setattr(settings,'storage_root',str(tmp_path)); h,f,c=setup(client,'mime@example.com')
 r=client.post(f'/api/v1/firms/{f}/clients/{c}/documents/upload',headers=h,files=[('files',('bad.pdf',b'not pdf','application/pdf'))]); assert r.status_code==415

def test_search_ready_only_and_abstention(client,db_session=None):
 h,f,c=setup(client,'search@example.com')
 # Search without indexed evidence must abstain.
 r=client.post(f'/api/v1/firms/{f}/clients/{c}/search',headers=h,json={'query':'temperature controlled deadline'}); assert r.status_code==200; assert r.json()['answer']=='Not found in the indexed documents.'
