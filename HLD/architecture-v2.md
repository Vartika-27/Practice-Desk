# Practice Desk V2 HLD

React/Vite -> FastAPI modular monolith -> PostgreSQL 17 + persistent file storage. A separate Python worker claims durable jobs with `FOR UPDATE SKIP LOCKED`. Tenant authorization is enforced server-side at firm, client and resource levels. Upload acknowledges stable document IDs before extraction. Extraction uses PyMuPDF for digital PDFs and OCR fallback for image-like pages; originals are immutable. Ready-only page-aware chunks feed retrieval. Production would scale API and workers independently, bound OCR concurrency per firm, monitor queue age/query latency, and move originals to object storage.

## Capacity assumptions
Prototype target: thousands of registered accountants, hundreds concurrently active, bursty filing-week uploads. Enforce 50 PDFs/client and 25 MiB/file by default. Production workers use per-firm fair scheduling/concurrency quotas; alert on oldest queued job, failure rate, OCR latency and p95 search latency. Dependency outage leaves durable jobs queued/retry-bounded while already Ready documents remain searchable.
