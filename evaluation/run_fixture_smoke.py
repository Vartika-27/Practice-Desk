"""Fast deterministic fixture smoke checks. Run from repository root after installing backend requirements."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import fitz
from app.services.extraction import extract_register_rows
from app.api.routes.search import _score
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('UBI_SDE_Dense_Demo_Fixtures')
reg=root/'02_Meridian_Venue_Works/04_GST_sectionwise_invoice_register.pdf'
pdf=fitz.open(reg); rows=[]
for i,p in enumerate(pdf): rows += extract_register_rows(p.get_text('text',sort=True),i+1)
assert len(rows)==173 and [r['row_number'] for r in rows]==list(range(1,174)), f'Expected 173 rows, got {len(rows)}'
q='What is the claim deadline for a delayed temperature-controlled shipment?'
generic='standard-delay remedy requests must be received within 30 calendar days after scheduled delivery.'
specific='for a delayed temperature-controlled shipment, a remedy request must be received within 14 calendar days after the scheduled delivery date. This specific rule overrides the standard shipment deadline.'
assert _score(q,specific,'13. Schedule C: temperature-controlled shipments') > _score(q,generic,'01. Scope and definitions')
print('PASS: 173 register rows preserved')
print('PASS: Schedule C specific deadline outranks generic deadline')
