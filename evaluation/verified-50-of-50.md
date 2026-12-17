# Practice Desk Fixture Evaluation
Run: `23fa2b38`
Passed: **50 / 50**

## PASS — AUTH-ownerA
- Expected: 201 registration
- Observed: HTTP 201
- Evidence: `{'access_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2NjIzNzM4Ni04NzI0LTRhMTYtYWUzYS0zNzJkMDk1NGRjMTQiLCJleHAiOjE3OTc1MDMwNDYsImlhdCI6MTc5NzQ5OTQ0Nn0.R2uBheoqnfL8-qTaqiD9sU5-Zr1HylmdazxIzZ9SrlQ', 'token_type': 'bearer', 'user': {'id': '66237386-8724-4a16-ae3a-372d0954dc14', 'email': 'pd`

## PASS — AUTH-unassignedA
- Expected: 201 registration
- Observed: HTTP 201
- Evidence: `{'access_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI4NDA5MzAxNi05OWMzLTQ3YjUtOTM0Zi02MjlmMGFjNTFkOTYiLCJleHAiOjE3OTc1MDMwNDYsImlhdCI6MTc5NzQ5OTQ0Nn0.Lp_IICfAC-qv8st8v-blT6stXCPtRjIwe14BzcDO5wI', 'token_type': 'bearer', 'user': {'id': '84093016-99c3-47b5-934f-629f0ac51d96', 'email': 'pd`

## PASS — AUTH-ownerB
- Expected: 201 registration
- Observed: HTTP 201
- Evidence: `{'access_token': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIwMGVhMGZhMy1kNmIzLTRhNzgtOWEyNS1lMGVhNzczMTBmZTYiLCJleHAiOjE3OTc1MDMwNDYsImlhdCI6MTc5NzQ5OTQ0Nn0.Emu_mUY3K3FNajSTb9qnXZyPNfNOz_Co1MT7FZHAGyE', 'token_type': 'bearer', 'user': {'id': '00ea0fa3-d6b3-4a78-9a25-e0ea77310fe6', 'email': 'pd`

## PASS — TEN-FIRM-A
- Expected: Firm A created
- Observed: HTTP 201; 5d1fa3d1-638c-40b9-bf07-635f0651a20a
- Evidence: `{'firm': {'id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'name': 'Evaluation Firm A 23fa2b38'}, 'role': 'owner'}`

## PASS — TEN-FIRM-B
- Expected: Firm B created
- Observed: HTTP 201; 5dab233c-4331-4595-962b-b7d9bdb28e39
- Evidence: `{'firm': {'id': '5dab233c-4331-4595-962b-b7d9bdb28e39', 'name': 'Evaluation Firm B 23fa2b38'}, 'role': 'owner'}`

## PASS — TEN-MEMBER
- Expected: Same-firm unassigned member created
- Observed: HTTP 201
- Evidence: `{'firm_id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'user_id': '84093016-99c3-47b5-934f-629f0ac51d96', 'email': 'pd-eval-23fa2b38-unassigneda@example.com', 'role': 'accountant'}`

## PASS — CLIENT-JUNIPER
- Expected: Client workspace created
- Observed: HTTP 201; fb184001-e8ab-4a8f-9694-0be449cccd87
- Evidence: `{'id': 'fb184001-e8ab-4a8f-9694-0be449cccd87', 'firm_id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'name': 'Juniper Transit'}`

## PASS — CLIENT-MERIDIAN
- Expected: Client workspace created
- Observed: HTTP 201; c4dd8ce8-49a2-4bc6-94b4-4893e4b81308
- Evidence: `{'id': 'c4dd8ce8-49a2-4bc6-94b4-4893e4b81308', 'firm_id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'name': 'Meridian Venue Works'}`

## PASS — CLIENT-CEDAR
- Expected: Client workspace created
- Observed: HTTP 201; f69c00be-e240-4202-a067-16a042c6e67b
- Evidence: `{'id': 'f69c00be-e240-4202-a067-16a042c6e67b', 'firm_id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'name': 'Cedar Fulfilment'}`

## PASS — CLIENT-OCR
- Expected: Client workspace created
- Observed: HTTP 201; bf7b9c11-4fe8-4a8f-9418-9dc363631754
- Evidence: `{'id': 'bf7b9c11-4fe8-4a8f-9418-9dc363631754', 'firm_id': '5d1fa3d1-638c-40b9-bf07-635f0651a20a', 'name': 'OCR and Recovery'}`

## PASS — TEN-UNASSIGNED
- Expected: Denied to same-firm unassigned member
- Observed: HTTP 404
- Evidence: `{'detail': 'Client workspace not found'}`

## PASS — TEN-CROSSFIRM
- Expected: Denied to another firm
- Observed: HTTP 404
- Evidence: `{'detail': 'Client workspace not found'}`

## PASS — UPLOAD-01_steel_tax_invoice.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=55739d36-7443-487e-baf2-9552c5900ffc; duplicate=False
- Evidence: `{'documents': [{'id': '55739d36-7443-487e-baf2-9552c5900ffc', 'name': '01_steel_tax_invoice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 49995, 'sha256': '1e40a37e2f4694e1f3dec029e27b35e17b0a490b1485660fab8885b88edf1632', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-02_timber_handwritten_scan.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=acad5db3-455e-41a3-b27c-52254bbed862; duplicate=False
- Evidence: `{'documents': [{'id': 'acad5db3-455e-41a3-b27c-52254bbed862', 'name': '02_timber_handwritten_scan.pdf', 'mime_type': 'application/pdf', 'size_bytes': 627351, 'sha256': 'b7c1446e981481a1a5d2275e3aba3ca5c41dd651ad3cf0ce0631820b794091cf', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-03_safety_footwear_invoice.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=b9b985f9-12f7-402d-9cf0-28dde6a3cb0f; duplicate=False
- Evidence: `{'documents': [{'id': 'b9b985f9-12f7-402d-9cf0-28dde6a3cb0f', 'name': '03_safety_footwear_invoice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 46319, 'sha256': 'a6a5ada8667c6733b76f145d3751d9655e05132cead00629c7de01b28292950c', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-01_steel_distributor_invoice.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=61c408bc-422f-45d0-9496-48bab24f7998; duplicate=False
- Evidence: `{'documents': [{'id': '61c408bc-422f-45d0-9496-48bab24f7998', 'name': '01_steel_distributor_invoice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 49797, 'sha256': 'dbabddc433752e456ec6de4e346c48914453fed2107cff83a20047dd2f67f069', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-02_credit_note_with_original_reference.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=bdc06e58-7195-4975-a645-db0520e920c9; duplicate=False
- Evidence: `{'documents': [{'id': 'bdc06e58-7195-4975-a645-db0520e920c9', 'name': '02_credit_note_with_original_reference.pdf', 'mime_type': 'application/pdf', 'size_bytes': 46178, 'sha256': 'de5c866cac49a13fc6e6b6a1396a5e07288363661d68062fdbb6b272175f13a8', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-03_manufacturer_registration_scan.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=74141e04-7b00-495b-9091-ea4d54d1e85b; duplicate=False
- Evidence: `{'documents': [{'id': '74141e04-7b00-495b-9091-ea4d54d1e85b', 'name': '03_manufacturer_registration_scan.pdf', 'mime_type': 'application/pdf', 'size_bytes': 157703, 'sha256': '8063cbae17cc78ac6c3f7435cf33c4921c0c27f68dc86d7a60cef001dc17063d', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-04_GST_sectionwise_invoice_register.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=13e818a9-0fa3-4960-8717-8d6c47f39d94; duplicate=False
- Evidence: `{'documents': [{'id': '13e818a9-0fa3-4960-8717-8d6c47f39d94', 'name': '04_GST_sectionwise_invoice_register.pdf', 'mime_type': 'application/pdf', 'size_bytes': 72250, 'sha256': 'dc621297ea46eca0db5cd09d7644e16cedd53f02134c5b62417fd49c677c49e4', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-01_cold_chain_service_notice.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=fd4cb98a-bbde-4d4f-86d0-4b732ea995f3; duplicate=False
- Evidence: `{'documents': [{'id': 'fd4cb98a-bbde-4d4f-86d0-4b732ea995f3', 'name': '01_cold_chain_service_notice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 68032, 'sha256': '3d1420ccf153a689495ab2089b4ee83d37eeb63612057f75bfd989234973ed5d', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-02_vendor_agreement_24_pages.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=9e939165-d154-4025-90a8-a62c5f0f3e53; duplicate=False
- Evidence: `{'documents': [{'id': '9e939165-d154-4025-90a8-a62c5f0f3e53', 'name': '02_vendor_agreement_24_pages.pdf', 'mime_type': 'application/pdf', 'size_bytes': 110043, 'sha256': '0134727018d99f56dfe6d2c83d18a0b64424159f104f71c90dc54db7434fd191', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-03_mixed_packet_handwritten_receiving_log.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=8b3e841b-5868-4fdf-a335-8667f5b7fe98; duplicate=False
- Evidence: `{'documents': [{'id': '8b3e841b-5868-4fdf-a335-8667f5b7fe98', 'name': '03_mixed_packet_handwritten_receiving_log.pdf', 'mime_type': 'application/pdf', 'size_bytes': 253202, 'sha256': '4f72ecfc8cc6e6ae6f86ff8d71c5f0d327092eb0829cb3bc769f7f63617f642d', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-01_text_invoice.pdf
- Expected: 202 upload
- Observed: HTTP 202; id=fb06867d-b811-46f8-a32e-aaa78ac4d429; duplicate=False
- Evidence: `{'documents': [{'id': 'fb06867d-b811-46f8-a32e-aaa78ac4d429', 'name': '01_text_invoice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 2167, 'sha256': '72d42deeb2ddf9a85b34efb99f4f01341c95a685d0593a6a47216453c5267426', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-03_scanned_invoice.png
- Expected: 202 upload
- Observed: HTTP 202; id=798e2b41-8471-43c0-84d7-26f94a862c7a; duplicate=False
- Evidence: `{'documents': [{'id': '798e2b41-8471-43c0-84d7-26f94a862c7a', 'name': '03_scanned_invoice.png', 'mime_type': 'image/png', 'size_bytes': 86847, 'sha256': '61a0489040bd2f2c6601c359158f534c2ef956d4e96d251e4865f4b252e72849', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-corrupted_invoice_expected_failure.pdf
- Expected: Accepted for background processing, or safely rejected if corrupt
- Observed: HTTP 202; id=0db631c5-ad88-4cd7-a981-6552c66b8397; duplicate=False
- Evidence: `{'documents': [{'id': '0db631c5-ad88-4cd7-a981-6552c66b8397', 'name': 'corrupted_invoice_expected_failure.pdf', 'mime_type': 'application/pdf', 'size_bytes': 59, 'sha256': 'dcd29f579d73fee5f6fb6c168a07e093152721805d89b596a2033c210f26f78a', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-timber_invoice_handwritten_page.png
- Expected: 202 upload
- Observed: HTTP 202; id=b01100b0-6288-47c0-8038-adda412539cc; duplicate=False
- Evidence: `{'documents': [{'id': 'b01100b0-6288-47c0-8038-adda412539cc', 'name': 'timber_invoice_handwritten_page.png', 'mime_type': 'image/png', 'size_bytes': 637055, 'sha256': 'b530be0345cfc602492691cba4025edd1e11f5ad2131dab0f00bea810d33adc0', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — UPLOAD-timber_invoice_handwritten_rotated.jpg
- Expected: 202 upload
- Observed: HTTP 202; id=3f45b43c-5b87-4575-91bb-a4b206820792; duplicate=False
- Evidence: `{'documents': [{'id': '3f45b43c-5b87-4575-91bb-a4b206820792', 'name': 'timber_invoice_handwritten_rotated.jpg', 'mime_type': 'image/jpeg', 'size_bytes': 306953, 'sha256': 'ff3ae3d1681d7a296d294427904db09f5d56674c683169e5d5862101b39f6b31', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': False}]}`

## PASS — OCR-06
- Expected: Exact same bytes deduplicated
- Observed: HTTP 202; duplicate=True
- Evidence: `{'documents': [{'id': '55739d36-7443-487e-baf2-9552c5900ffc', 'name': '01_steel_tax_invoice.pdf', 'mime_type': 'application/pdf', 'size_bytes': 49995, 'sha256': '1e40a37e2f4694e1f3dec029e27b35e17b0a490b1485660fab8885b88edf1632', 'status': 'queued', 'extraction_status': 'pending', 'indexing_status': 'pending', 'page_count': None, 'error': None, 'duplicate': True}]}`

## PASS — PROCESS-01_steel_tax_invoice.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "55739d36-7443-487e-baf2-9552c5900ffc", "name": "01_steel_tax_invoice.pdf", "mime_type": "application/pdf", "size_bytes": 49995, "sha256": "1e40a37e2f4694e1f3dec029e27b35e17b0a490b1485660fab8885b88edf1632", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 2, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-02_timber_handwritten_scan.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "acad5db3-455e-41a3-b27c-52254bbed862", "name": "02_timber_handwritten_scan.pdf", "mime_type": "application/pdf", "size_bytes": 627351, "sha256": "b7c1446e981481a1a5d2275e3aba3ca5c41dd651ad3cf0ce0631820b794091cf", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 2, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-03_safety_footwear_invoice.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "b9b985f9-12f7-402d-9cf0-28dde6a3cb0f", "name": "03_safety_footwear_invoice.pdf", "mime_type": "application/pdf", "size_bytes": 46319, "sha256": "a6a5ada8667c6733b76f145d3751d9655e05132cead00629c7de01b28292950c", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-01_steel_distributor_invoice.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "61c408bc-422f-45d0-9496-48bab24f7998", "name": "01_steel_distributor_invoice.pdf", "mime_type": "application/pdf", "size_bytes": 49797, "sha256": "dbabddc433752e456ec6de4e346c48914453fed2107cff83a20047dd2f67f069", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 2, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-02_credit_note_with_original_reference.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "bdc06e58-7195-4975-a645-db0520e920c9", "name": "02_credit_note_with_original_reference.pdf", "mime_type": "application/pdf", "size_bytes": 46178, "sha256": "de5c866cac49a13fc6e6b6a1396a5e07288363661d68062fdbb6b272175f13a8", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-03_manufacturer_registration_scan.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "74141e04-7b00-495b-9091-ea4d54d1e85b", "name": "03_manufacturer_registration_scan.pdf", "mime_type": "application/pdf", "size_bytes": 157703, "sha256": "8063cbae17cc78ac6c3f7435cf33c4921c0c27f68dc86d7a60cef001dc17063d", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-04_GST_sectionwise_invoice_register.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "13e818a9-0fa3-4960-8717-8d6c47f39d94", "name": "04_GST_sectionwise_invoice_register.pdf", "mime_type": "application/pdf", "size_bytes": 72250, "sha256": "dc621297ea46eca0db5cd09d7644e16cedd53f02134c5b62417fd49c677c49e4", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 7, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-01_cold_chain_service_notice.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "fd4cb98a-bbde-4d4f-86d0-4b732ea995f3", "name": "01_cold_chain_service_notice.pdf", "mime_type": "application/pdf", "size_bytes": 68032, "sha256": "3d1420ccf153a689495ab2089b4ee83d37eeb63612057f75bfd989234973ed5d", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 2, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-02_vendor_agreement_24_pages.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "9e939165-d154-4025-90a8-a62c5f0f3e53", "name": "02_vendor_agreement_24_pages.pdf", "mime_type": "application/pdf", "size_bytes": 110043, "sha256": "0134727018d99f56dfe6d2c83d18a0b64424159f104f71c90dc54db7434fd191", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 24, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-03_mixed_packet_handwritten_receiving_log.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "8b3e841b-5868-4fdf-a335-8667f5b7fe98", "name": "03_mixed_packet_handwritten_receiving_log.pdf", "mime_type": "application/pdf", "size_bytes": 253202, "sha256": "4f72ecfc8cc6e6ae6f86ff8d71c5f0d327092eb0829cb3bc769f7f63617f642d", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 2, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-01_text_invoice.pdf
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "fb06867d-b811-46f8-a32e-aaa78ac4d429", "name": "01_text_invoice.pdf", "mime_type": "application/pdf", "size_bytes": 2167, "sha256": "72d42deeb2ddf9a85b34efb99f4f01341c95a685d0593a6a47216453c5267426", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-03_scanned_invoice.png
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "798e2b41-8471-43c0-84d7-26f94a862c7a", "name": "03_scanned_invoice.png", "mime_type": "image/png", "size_bytes": 86847, "sha256": "61a0489040bd2f2c6601c359158f534c2ef956d4e96d251e4865f4b252e72849", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-corrupted_invoice_expected_failure.pdf
- Expected: Failed independently
- Observed: failed
- Evidence: `{"id": "0db631c5-ad88-4cd7-a981-6552c66b8397", "name": "corrupted_invoice_expected_failure.pdf", "mime_type": "application/pdf", "size_bytes": 59, "sha256": "dcd29f579d73fee5f6fb6c168a07e093152721805d89b596a2033c210f26f78a", "status": "failed", "extraction_status": "failed", "indexing_status": "pending", "page_count": null, "error": "Failed to open stream", "jobs": [{"stage": "extraction", "status": "failed", "attempts": 3, "last_error": "Failed to open stream"}]}`

## PASS — PROCESS-timber_invoice_handwritten_page.png
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "b01100b0-6288-47c0-8038-adda412539cc", "name": "timber_invoice_handwritten_page.png", "mime_type": "image/png", "size_bytes": 637055, "sha256": "b530be0345cfc602492691cba4025edd1e11f5ad2131dab0f00bea810d33adc0", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — PROCESS-timber_invoice_handwritten_rotated.jpg
- Expected: Ready
- Observed: ready
- Evidence: `{"id": "3f45b43c-5b87-4575-91bb-a4b206820792", "name": "timber_invoice_handwritten_rotated.jpg", "mime_type": "image/jpeg", "size_bytes": 306953, "sha256": "ff3ae3d1681d7a296d294427904db09f5d56674c683169e5d5862101b39f6b31", "status": "ready", "extraction_status": "completed", "indexing_status": "completed", "page_count": 1, "error": null, "jobs": [{"stage": "extraction", "status": "completed", "attempts": 1, "last_error": null}, {"stage": "indexing", "status": "completed", "attempts": 1, "last_error": null}]}`

## PASS — MER-06
- Expected: 173 tax-line rows
- Observed: HTTP 200; rows=173
- Evidence: `[{'row_number': 1, 'page_number': 1, 'section': 'B2B', 'raw_text': '1      B2B           Oct 2026         Mallowleaf Events            05DEMOX0830D1ZX      05-Demo district      MVW-0514            01/10/2026       18%       1,158.00        208.44        1,366.44'}, {'row_number': 2, 'page_number': 1, 'section': 'B2B', 'raw_text': '2      B2B           Oct 2026         Mallowleaf Events            05DEMOX0830D1ZX      05-Demo district      MVW-0514            01/10/2026       18%       1,947.00        350.46        2,297.46'}, {'row_number': 3, 'page_number': 1, 'section': 'B2B', 'raw_text': '`

## PASS — JUN-Q1
- Expected: Evidence-backed answer
- Observed: HTTP 200; answer='CT-205 | 02 DEC 2026 | INR | printed training specimen SUPPLIER / BILLED FROM REFERENCE / DISPATCH | Legal name: Cedarline Timber Company Document no.: CT-205 | GSTIN sample: OSDEM'; citations=[('02_timber_handwritten_scan.pdf', 1), ('02_timber_handwritten_scan.pdf', 2), ('01_steel_tax_invoice.pdf', 1), ('01_steel_tax_invoice.pdf', 2)]
- Evidence: `{"query": "Who supplied our steel stock, timber and safety shoes? What GSTIN is listed for the timber supplier?", "answer": "CT-205 | 02 DEC 2026 | INR | printed training specimen SUPPLIER / BILLED FROM REFERENCE / DISPATCH | Legal name: Cedarline Timber Company Document no.: CT-205 | GSTIN sample: OSDEMOX0205T1ZX PO / Original invoice: PO-CT-205 Branch: Unit 38 / Fictional Trade Park | | Ack / shipment: DEMO-ACK-CT-205 Supply location: Demo District 000000 | | Delivery note: DN-CT-205 Email: dispatch@fixture.example Terms: Net 30 / after acceptance Document series: TRAINING / NO LIVE REGISTRY`

## PASS — MER-Q1
- Expected: Evidence-backed answer
- Observed: HTTP 200; answer='GST Registration Record Synthetic reference specimen | Status: ACTIVE IN THIS DEMO ONLY\n\nREGISTRANT PROFILE\n\nLegal name: Arcbeam Rolling Works\n\nTrade name: Arcbeam Industrial Steel'; citations=[('03_manufacturer_registration_scan.pdf', 1), ('02_credit_note_with_original_reference.pdf', 1), ('01_steel_distributor_invoice.pdf', 1), ('01_steel_distributor_invoice.pdf', 2)]
- Evidence: `{"query": "Who supplied our steel, who manufactured it, and what GSTIN belongs to the manufacturer?", "answer": "GST Registration Record Synthetic reference specimen | Status: ACTIVE IN THIS DEMO ONLY\n\nREGISTRANT PROFILE\n\nLegal name: Arcbeam Rolling Works\n\nTrade name: Arcbeam Industrial Steel\n\nGSTIN sample: OSDEMOX0105A1ZX\n\nTraining registry number: DEMO-REG-ARW-0105,\n\nConstitution: Fictional partnership\n\nEffective from: 01 April 2026\n\nMain activity: Manufacturer of structural steel\n\nPremises role Code Location / activity Record status\n\nPrincipal ARW-MO1 Fixture industrial `

## PASS — CED-Q1
- Expected: Evidence-backed answer
- Observed: HTTP 200; answer='Vendor Service Agreement\n\nBluefen Logistics and Cedar Fulfilment | BA-420 | revision B | section 13\n\n13. Schedule C: temperature-controlled shipments\n\n13.1 Applicability\n\nThis sect'; citations=[('02_vendor_agreement_24_pages.pdf', 13), ('02_vendor_agreement_24_pages.pdf', 11), ('02_vendor_agreement_24_pages.pdf', 12), ('02_vendor_agreement_24_pages.pdf', 13)]
- Evidence: `{"query": "What is the claim deadline for a delayed temperature-controlled shipment?", "answer": "Vendor Service Agreement\n\nBluefen Logistics and Cedar Fulfilment | BA-420 | revision B | section 13\n\n13. Schedule C: temperature-controlled shipments\n\n13.1 Applicability\n\nThis section applies to a shipment with a cold-chain classification on the shipment record. Read it with the relevant order and any signed schedules. If no shipment record identifies the applicable category, do not assume that an example category applies. The responsible operator records the case under the contract identi`

## PASS — CED-Q2
- Expected: Evidence-backed answer
- Observed: HTTP 200; answer='Keep the originating document, the date of the source event and the date it was entered into the case record. For conflicting records, attach both versions and state the reason for'; citations=[('02_vendor_agreement_24_pages.pdf', 22), ('02_vendor_agreement_24_pages.pdf', 1), ('02_vendor_agreement_24_pages.pdf', 2), ('02_vendor_agreement_24_pages.pdf', 3)]
- Evidence: `{"query": "Does the service notice state a different deadline, or does the agreement supply it?", "answer": "Keep the originating document, the date of the source event and the date it was entered into the case record. For conflicting records, attach both versions and state the reason for any corrected entry. Where a mandatory field is missing, mark it unavailable, notify the case owner and preserve the rest of the record. Never assign a substitute value just to complete a report.\n\n22.4 Responsibilities at handoff\n\nThe sender retains a copy of the submitted records. The receiving desk ackn`

## PASS — CED-Q3
- Expected: Evidence-backed answer
- Observed: HTTP 200; answer='Vendor Service Agreement\n\nBluefen Logistics and Cedar Fulfilment | BA-420 | revision B | section 23\n\n23. Change control and precedence\n\n23.1 Applicability\n\nThis section applies to '; citations=[('02_vendor_agreement_24_pages.pdf', 23), ('02_vendor_agreement_24_pages.pdf', 23), ('02_vendor_agreement_24_pages.pdf', 1), ('02_vendor_agreement_24_pages.pdf', 2)]
- Evidence: `{"query": "What is the precedence rule?", "answer": "Vendor Service Agreement\n\nBluefen Logistics and Cedar Fulfilment | BA-420 | revision B | section 23\n\n23. Change control and precedence\n\n23.1 Applicability\n\nThis section applies to a change issued against a named agreement revision. Read it with the relevant order and any signed schedules. If no shipment record identifies the applicable category, do not assume that an example category applies. The responsible operator records the case under the contract identifier and associates supporting files with the original shipment record.\n\n2`

## PASS — CED-NOANSWER
- Expected: Honest abstention
- Observed: HTTP 200; answer='Not found in the indexed documents.'; citations=[]
- Evidence: `{"query": "What is the CEO's favorite color?", "answer": "Not found in the indexed documents.", "citations": []}`
