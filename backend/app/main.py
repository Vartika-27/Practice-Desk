from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import auth,firms,clients,documents,search
app=FastAPI(title=settings.app_name,version="2.1.0")
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origin_list,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
for r in (auth.router,firms.router,clients.router,documents.router,search.router): app.include_router(r,prefix=settings.api_v1_prefix)
@app.get("/health",tags=["health"])
def health(): return {"status":"ok","service":"practice-desk-api","version":"2.1.0"}
