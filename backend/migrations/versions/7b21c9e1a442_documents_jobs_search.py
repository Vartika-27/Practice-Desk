"""documents jobs extraction and search
Revision ID: 7b21c9e1a442
Revises: 160115f95423
"""
from alembic import op
import sqlalchemy as sa
revision='7b21c9e1a442'; down_revision='160115f95423'; branch_labels=None; depends_on=None

def upgrade():
    op.create_table('documents',
      sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('uploaded_by_user_id',sa.Uuid(),nullable=False),
      sa.Column('original_filename',sa.String(255),nullable=False),sa.Column('storage_key',sa.String(500),nullable=False),sa.Column('mime_type',sa.String(100),nullable=False),sa.Column('size_bytes',sa.Integer(),nullable=False),sa.Column('sha256',sa.String(64),nullable=False),
      sa.Column('status',sa.String(20),nullable=False),sa.Column('extraction_status',sa.String(20),nullable=False),sa.Column('indexing_status',sa.String(20),nullable=False),sa.Column('page_count',sa.Integer()),sa.Column('error_message',sa.Text()),sa.Column('created_at',sa.DateTime(timezone=True),nullable=False),sa.Column('updated_at',sa.DateTime(timezone=True),nullable=False),
      sa.ForeignKeyConstraint(['firm_id','client_id'],['clients.firm_id','clients.id'],ondelete='CASCADE'),sa.ForeignKeyConstraint(['uploaded_by_user_id'],['users.id'],ondelete='RESTRICT'),sa.UniqueConstraint('storage_key'),sa.UniqueConstraint('firm_id','client_id','sha256',name='uq_document_workspace_sha256'),sa.CheckConstraint("status IN ('queued','processing','ready','failed')",name='valid_document_status'))
    op.create_index('ix_documents_firm_id','documents',['firm_id']); op.create_index('ix_documents_client_id','documents',['client_id']); op.create_index('ix_documents_sha256','documents',['sha256'])
    op.create_table('processing_jobs',sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('document_id',sa.Uuid(),nullable=False),sa.Column('stage',sa.String(30),nullable=False),sa.Column('status',sa.String(20),nullable=False),sa.Column('attempts',sa.Integer(),nullable=False),sa.Column('max_attempts',sa.Integer(),nullable=False),sa.Column('available_at',sa.DateTime(timezone=True),nullable=False),sa.Column('locked_at',sa.DateTime(timezone=True)),sa.Column('last_error',sa.Text()),sa.Column('created_at',sa.DateTime(timezone=True),nullable=False),sa.ForeignKeyConstraint(['document_id'],['documents.id'],ondelete='CASCADE'),sa.UniqueConstraint('document_id','stage',name='uq_job_document_stage'),sa.CheckConstraint("status IN ('queued','processing','completed','failed')",name='valid_job_status'))
    for c in ('firm_id','client_id','document_id','available_at'): op.create_index(f'ix_processing_jobs_{c}','processing_jobs',[c])
    op.create_table('document_pages',sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('document_id',sa.Uuid(),nullable=False),sa.Column('page_number',sa.Integer(),nullable=False),sa.Column('text',sa.Text(),nullable=False),sa.Column('extraction_method',sa.String(30),nullable=False),sa.Column('ocr_confidence',sa.String(30)),sa.Column('warnings_json',sa.Text()),sa.ForeignKeyConstraint(['document_id'],['documents.id'],ondelete='CASCADE'),sa.UniqueConstraint('document_id','page_number',name='uq_document_page_number'))
    for c in ('firm_id','client_id','document_id'): op.create_index(f'ix_document_pages_{c}','document_pages',[c])
    op.create_table('extraction_fields',sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('document_id',sa.Uuid(),nullable=False),sa.Column('page_number',sa.Integer(),nullable=False),sa.Column('field_name',sa.String(80),nullable=False),sa.Column('value',sa.Text()),sa.Column('confidence',sa.String(20),nullable=False),sa.Column('source_anchor',sa.Text()),sa.ForeignKeyConstraint(['document_id'],['documents.id'],ondelete='CASCADE'))
    for c in ('firm_id','client_id','document_id'): op.create_index(f'ix_extraction_fields_{c}','extraction_fields',[c])
    op.create_table('document_chunks',sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('document_id',sa.Uuid(),nullable=False),sa.Column('page_number',sa.Integer(),nullable=False),sa.Column('chunk_index',sa.Integer(),nullable=False),sa.Column('content',sa.Text(),nullable=False),sa.Column('parent_section',sa.Text()),sa.ForeignKeyConstraint(['document_id'],['documents.id'],ondelete='CASCADE'))
    for c in ('firm_id','client_id','document_id'): op.create_index(f'ix_document_chunks_{c}','document_chunks',[c])

def downgrade():
    for t in ('document_chunks','extraction_fields','document_pages','processing_jobs','documents'): op.drop_table(t)
