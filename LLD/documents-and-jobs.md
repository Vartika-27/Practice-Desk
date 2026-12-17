# Documents, jobs, retrieval LLD

Upload validates membership, MIME + magic bytes, size and workspace PDF count; computes SHA-256; duplicate bytes in the same workspace return the existing document. Storage paths are generated UUID keys, never filenames. A unique `(firm_id, client_id, sha256)` constraint protects races.

Jobs are durable and unique per `(document_id, stage)`. Extraction writes page records idempotently, then queues indexing. Indexing replaces chunks idempotently and only then marks the document Ready. Stale Processing jobs can be re-queued after worker restart. Attempts are bounded and errors are isolated per document.

Search filters firm + client + Ready status before scoring chunks. No hit returns `Not found in the indexed documents.` Citations include document identity, 1-based page, passage, source anchor and authorized download path.
