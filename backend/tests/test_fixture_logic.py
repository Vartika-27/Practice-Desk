from pathlib import Path
from app.services.extraction import extract_register_rows, detect_parent_section, chunks
from app.api.routes.search import _score

def test_register_parser_preserves_repeated_document_lines():
    text='''1 B2B Oct 2026 A 05DEMOX0001D1ZX 05-Demo district MVW-1 01/10/2026 18% 1,000.00 180.00 1,180.00\n2 B2B Oct 2026 A 05DEMOX0001D1ZX 05-Demo district MVW-1 01/10/2026 5% 500.00 25.00 525.00'''
    rows=extract_register_rows(text,1); assert len(rows)==2; assert rows[0]['row_number']==1 and rows[1]['row_number']==2

def test_specific_temperature_clause_outscores_generic_deadline():
    q='What is the claim deadline for a delayed temperature-controlled shipment?'
    generic='standard-delay remedy requests must be received within 30 calendar days after scheduled delivery.'
    specific='for a delayed temperature-controlled shipment, a remedy request must be received within 14 calendar days after the scheduled delivery date. This specific rule overrides the standard shipment deadline.'
    assert _score(q,specific,'13. Schedule C: temperature-controlled shipments') > _score(q,generic,'01. Scope and definitions')

def test_parent_section_detected():
    assert detect_parent_section('13. Schedule C: temperature-controlled shipments\n13.1 Applicability')=='13. Schedule C: temperature-controlled shipments'
