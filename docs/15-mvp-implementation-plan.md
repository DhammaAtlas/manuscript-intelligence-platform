# MVP implementation plan — phase gates

**No implementation yet; prerequisites research and adversarial architecture review.** This is not a checklist that certifies accuracy. Existing systems/schedules remain unchanged.

| Phase | Work | Exit evidence |
|---|---|---|
| 0 Discovery | inventory existing repositories and direct proposed repo lookup; source/rights register; OCR, alignment and evaluation research | actual catalogue/asset permission citations and exact bounded image/metadata pins; viable CPU baseline; legal unknowns held |
| 1 Architecture | all required 01–20 docs drafts; exact evidence schemas, chosen stack, UI wireframe, security/rights and cost assumptions, decision log | coherent contracts and no private identifiers in public draft; no code release |
| 2 Critical review | separate adversarial reviewers cover architecture, textual criticism, linguistics, evaluation, privacy, UX, OSS and costs | identify challenges and revise; distinguish AI review from independent external study. Establish baseline plan and future numeric thresholds, not invented scores. |
| 3 Setup | repeat duplicate lookup, create isolated repo only then; branch, Python CLI, schema tests, gitignore local data, docs, offline CI | clean branch/test fixture, no other repo writes; public/private code visibility scoped and licensing recorded |
| 4 Vertical slice | legal bounded image import, immutable source, geometry, Tesseract sin baseline, correction versions, review and export validation; synthetic fallback clearly labelled | exact master/derivative SHA replay, local image/candidate display, human reviewer route, export privacy/role mutations fail closed; real accuracy reported only with real independent ground truth |
| 5 Comparison | demonstrate actual corresponding passages in two OPenn Pāli Mahābodhivaṃsa witnesses; retain separate Wellcome Sinhala paraphrase (different work/genre). Range alignment, variants and uncertainty | exact regions/reading versions, documented correspondence and independent adjudication or explicit unaligned hold. Synthetic alignment tests do not establish real parallel. |
| 6 Research UI | EN/SI explorer, image zoom, transcription workspace, parallel viewer, variant dossier and queue/dashboard | keyboard/screen reader and mobile tests, source version/rights labels, no forced clipping, responsive and performance measurements |
| 7 Integration | versioned read-only export adapter, pinned public references/ontology, TEI/IIIF validation | independent schema validation and compatibility; no changes to existing datasets; rights-export gate |
| 8 Release | run all gates on exact branch, PR CI, tested immutable output and privacy/audit report. Owner approves consequential public evidence/site | candidate not promoted unless rights and reviewers permit; no external peer review claimed. Read back released commit/build and record known limitations. |

First vertical slice target: one legally permitted collection selected from OPenn images, bounded folios chosen by native sequence, one exact crop and ordinal receipt, at least one actual candidate + distinct human correction event (if authorized reviewer available). Human reviewer shortage is real blocker to certification; release code/synthetic demo only and label real data held. The two OPenn witnesses represent Pāli Mahābodhivaṃsa but folio numbering is not correspondence. Inspect exact matching passages after rights and transcription quality review. A Sinhala paraphrase demonstrates language/script handling, not a translation pair. Do not overclaim machine OCR throughput or benchmark representativeness.

Priority tasks after review: (1) source/rights+fixture integrity schema and crash-safe blob store, (2) eligible image import plus deterministic OCR candidate and versioned correction, (3) independent evaluation/reference and one proven alignment/export. Estimate durations only after compute/reviewer availability measured.

## Review revision — 31 December 2026
IR01–06: code and synthetic fixture workflow only after design correction; real import/candidate attempt gated by exact action rights and source pins. Real qualified human review and real publication deferred. Sinhala model absent, explicit unavailable. Synthetic review simulation only. Local import, no network. Real accuracy/alignment and full UI held.
