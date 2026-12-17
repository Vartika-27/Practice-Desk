# Evaluation

Run `pytest -q` for repeatable foundation/upload/retrieval checks. Do not record fixture tests as passed until executed against the supplied fixtures. Required next checks: PostgreSQL migration, digital PDF extraction, OCR availability, corrupted PDF isolation, 173-line register preservation, Cedar page-13/page-23 retrieval, cross-firm denial, retry recovery and repeat-query cache/invalidation.
