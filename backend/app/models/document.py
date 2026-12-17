import uuid
from datetime import datetime, timezone
from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, ForeignKeyConstraint, Integer, String, Text, UniqueConstraint, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

def utcnow(): return datetime.now(timezone.utc)

class Document(Base):
    __tablename__ = "documents"
    __table_args__ = (
        ForeignKeyConstraint(["firm_id", "client_id"], ["clients.firm_id", "clients.id"], ondelete="CASCADE", name="fk_document_client_scope"),
        UniqueConstraint("firm_id", "client_id", "sha256", name="uq_document_workspace_sha256"),
        CheckConstraint("status IN ('queued','processing','ready','failed')", name="valid_document_status"),
    )
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), nullable=False, index=True)
    client_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), nullable=False, index=True)
    uploaded_by_user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_key: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    size_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(20), default="queued", nullable=False)
    extraction_status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)
    indexing_status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)
    page_count: Mapped[int|None] = mapped_column(Integer)
    error_message: Mapped[str|None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False)
    pages: Mapped[list["DocumentPage"]] = relationship(back_populates="document", cascade="all, delete-orphan")
    jobs: Mapped[list["ProcessingJob"]] = relationship(back_populates="document", cascade="all, delete-orphan")

class ProcessingJob(Base):
    __tablename__="processing_jobs"
    __table_args__=(UniqueConstraint("document_id","stage",name="uq_job_document_stage"), CheckConstraint("status IN ('queued','processing','completed','failed')",name="valid_job_status"),)
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    client_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    document_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),nullable=False,index=True)
    stage: Mapped[str]=mapped_column(String(30),nullable=False)
    status: Mapped[str]=mapped_column(String(20),default="queued",nullable=False)
    attempts: Mapped[int]=mapped_column(Integer,default=0,nullable=False)
    max_attempts: Mapped[int]=mapped_column(Integer,default=3,nullable=False)
    available_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,nullable=False,index=True)
    locked_at: Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    last_error: Mapped[str|None]=mapped_column(Text)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=utcnow,nullable=False)
    document: Mapped["Document"]=relationship(back_populates="jobs")

class DocumentPage(Base):
    __tablename__="document_pages"
    __table_args__=(UniqueConstraint("document_id","page_number",name="uq_document_page_number"),)
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    client_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    document_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),nullable=False,index=True)
    page_number: Mapped[int]=mapped_column(Integer,nullable=False)
    text: Mapped[str]=mapped_column(Text,default="",nullable=False)
    extraction_method: Mapped[str]=mapped_column(String(30),nullable=False)
    ocr_confidence: Mapped[str|None]=mapped_column(String(30))
    warnings_json: Mapped[str|None]=mapped_column(Text)
    document: Mapped["Document"]=relationship(back_populates="pages")

class ExtractionField(Base):
    __tablename__="extraction_fields"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    client_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    document_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),nullable=False,index=True)
    page_number: Mapped[int]=mapped_column(Integer,nullable=False)
    field_name: Mapped[str]=mapped_column(String(80),nullable=False)
    value: Mapped[str|None]=mapped_column(Text)
    confidence: Mapped[str]=mapped_column(String(20),default="deterministic",nullable=False)
    source_anchor: Mapped[str|None]=mapped_column(Text)

class DocumentChunk(Base):
    __tablename__="document_chunks"
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    client_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    document_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),nullable=False,index=True)
    page_number: Mapped[int]=mapped_column(Integer,nullable=False)
    chunk_index: Mapped[int]=mapped_column(Integer,nullable=False)
    content: Mapped[str]=mapped_column(Text,nullable=False)
    parent_section: Mapped[str|None]=mapped_column(Text)


class ExtractedTableRow(Base):
    __tablename__="extracted_table_rows"
    __table_args__=(UniqueConstraint("document_id","row_number",name="uq_table_row_document_number"),)
    id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),primary_key=True,default=uuid.uuid4)
    firm_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    client_id: Mapped[uuid.UUID]=mapped_column(Uuid(as_uuid=True),nullable=False,index=True)
    document_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),nullable=False,index=True)
    page_number: Mapped[int]=mapped_column(Integer,nullable=False)
    row_number: Mapped[int]=mapped_column(Integer,nullable=False)
    section: Mapped[str|None]=mapped_column(String(40))
    raw_text: Mapped[str]=mapped_column(Text,nullable=False)
