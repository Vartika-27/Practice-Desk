# Practice Desk V2 — High-Level Design (working draft)

## Architecture style

A modular monolith with independently deployed API and worker processes. PostgreSQL is the system of record and initially also provides durable job coordination and full-text search. Original files live in private persistent object storage in deployment; local development uses a private filesystem directory.

## Trust boundaries

- Browser: untrusted. Firm/client identifiers from requests are selectors, never proof of access.
- API: authenticates users and checks firm membership, firm role, client membership and resource ownership before returning or mutating tenant data.
- Worker: claims persisted jobs and processes only server-created document records. It does not trust document text as instructions.
- Database: composite foreign keys preserve firm/client ownership consistency; application authorization remains mandatory.

## Main flow

1. Browser uploads to API after workspace authorization.
2. API validates content and stores an immutable original under a generated storage key.
3. API persists document and job, then returns stable IDs.
4. Worker claims a job, extracts pages/blocks/tables and writes results transactionally by stage.
5. Worker creates chunks and search indexes.
6. Document becomes Ready only after required extraction and indexing stages succeed.
7. Search filters by authorized firm/client and Ready status before ranking evidence.
8. Citation resolution repeats authorization checks before opening the original or page evidence.

## Scaling and fairness (prototype design)

Run API and worker separately. Bound OCR concurrency globally and per firm; use fair job claiming rather than allowing one firm's backlog to monopolize all worker slots. Monitor queue age, queue depth per firm, extraction/indexing duration, failure/retry rate, database pool saturation and p95 search latency. Scale API replicas for request load and worker replicas for backlog while respecting OCR concurrency limits.

Capacity numbers will be finalized with measured prototype throughput rather than invented benchmark claims.
