"""preserve extracted table rows
Revision ID: c94f0a7e1b20
Revises: 7b21c9e1a442
"""
from alembic import op
import sqlalchemy as sa
revision='c94f0a7e1b20'; down_revision='7b21c9e1a442'; branch_labels=None; depends_on=None
def upgrade():
    op.create_table('extracted_table_rows',sa.Column('id',sa.Uuid(),primary_key=True),sa.Column('firm_id',sa.Uuid(),nullable=False),sa.Column('client_id',sa.Uuid(),nullable=False),sa.Column('document_id',sa.Uuid(),nullable=False),sa.Column('page_number',sa.Integer(),nullable=False),sa.Column('row_number',sa.Integer(),nullable=False),sa.Column('section',sa.String(40)),sa.Column('raw_text',sa.Text(),nullable=False),sa.ForeignKeyConstraint(['document_id'],['documents.id'],ondelete='CASCADE'),sa.UniqueConstraint('document_id','row_number',name='uq_table_row_document_number'))
    for c in ('firm_id','client_id','document_id'): op.create_index(f'ix_extracted_table_rows_{c}','extracted_table_rows',[c])
def downgrade(): op.drop_table('extracted_table_rows')
