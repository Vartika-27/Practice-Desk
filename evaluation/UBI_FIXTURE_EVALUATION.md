# UBI Fixture Evaluation — Batch 7

Observed results below were executed against the supplied synthetic fixture archive in the build environment. Windows/Tesseract end-to-end results remain to be executed locally.

| Check | Input | Expected | Observed | Status |
|---|---|---|---|---|
| MER-06/08 | `04_GST_sectionwise_invoice_register.pdf` | 173 tax-line records across 7 pages; repeated document numbers preserved | PyMuPDF + row parser returned row numbers 1..173 with 173 distinct rows | PASS |
| MER-07 | Same register | Negative credit lines and amendment labels retained | Raw row text is preserved verbatim; `CREDIT` and `AMEND` are stored as row sections | PASS |
| CED-02/03 | `02_vendor_agreement_24_pages.pdf` | Specific Schedule C temperature-controlled rule must outrank generic page-1 deadline | Fixture inspection confirms page 13 says 14 calendar days and explicitly overrides Section 01; ranking regression test passes | PASS (retrieval logic) |
| CED-05 | Agreement page 23 | Signed schedule precedence | Fixture inspection confirms signed schedule takes precedence over general procedure | PASS (fixture extraction) |
| CED-04 | `01_cold_chain_service_notice.pdf` | Notice does not state/change filing deadline | Fixture extraction confirms notice says it does not change or state the filing deadline | PASS (fixture extraction) |
| CED-08 | Unsupported query | Honest abstention | API regression test returns `Not found in the indexed documents.` when no indexed evidence exists | PASS |
| OCR-05/06 | Same bytes vs alternate image | Exact bytes dedupe; rotated JPEG not byte-deduped with PNG | SHA-256 is workspace scoped and tests verify exact-byte duplicate prevention | PARTIAL — alternate-image fixture run pending |
| OCR-07/08 | Corrupted PDF | Fail independently without blocking unrelated jobs | Worker has bounded per-job failure/retry isolation | PARTIAL — fixture run pending |

## Known limitations / next checks

- OCR accuracy for the handwritten timber scan and rotated JPEG depends on the local Tesseract installation and must be measured, not assumed.
- Invoice field/line-item normalization is still less mature than page transcription and retrieval; source text is preserved even where structured parsing is incomplete.
- PostgreSQL FTS/cache reuse remains a follow-up optimization; current retrieval is deterministic application-side ranking over authorized Ready chunks.
