# Research backlog

**Prioritized for an evidence-first standalone project.** All hypotheses pending actual validation. Existing projects continue independently.

| Priority / issue | Question or task | Definition of done / dependency |
|---|---|---|
| P0 SRC-1 | Verify action-level source licences and acquisition pins for OPenn ASU3970/ASU4006 and separately chosen Sinhala sample | exact official item URL, rights text/date, allowed actions, media/metadata SHA-256, endpoints and native folio IDs; restricted/unknown held. 03/source reviewer evidence. |
| P0 ARCH-2 | Adversarial review across 8 requested disciplines | record findings, severity, revisions and remaining blockers, no fake external peer review; 18. |
| P0 REF-3 | Establish real independent character-level reference and reviewer availability | reviewer roles, rights to annotation, manuscript-disjoint split, damage/uncertainty policy, source/date. If unavailable, synthetic fixture capability only. |
| P0 PIPE-4 | Source custody, geometry and offline candidate pipeline | exact source/derivative digest, test corruption/known transforms, deterministic candidate contract, crash/resume. |
| P1 OCR-5 | Tesseract historical Sinhala CPU baseline and segmentation comparisons | identical source/review reference, CER/WER/line coverage and time/page; uncertainty and false-high confidence. No direct transfer from modern benchmark. |
| P1 HTR-6 | Kraken HTR challenger, then optional TrOCR/Paddle/VLM | independent manuscript-disjoint gold, licence/model/tool versions, CPU/GPU comparison, improvement with uncertainty; held if no compatible data. |
| P1 ALIGN-7 | Demonstrate actual parallel passage across two Pāli witnesses | exact independent folio/crop readings and ordered range correspondence; not same folio number assumption; adjudicate ambiguity. |
| P1 VAR-8 | Orthographic vs substantive variant apparatus | independent category adjudication, 1:N and gaps, translation != contradiction; TEI roundtrip. |
| P1 UI-9 | Accessible source viewer+review workspace | original/derivative, uncertainty and version status, mobile and EN/SI, measured latency and accessibility. |
| P1 EXPORT-10 | Versioned approved metadata export compatible with existing receipt/ontology references | exact manifest, schema validation, no automatic upstream writes, privacy/rights negative cases. |
| P2 LANGUAGE-11 | Add reversible script conversion and historical orthography comparison | per-script test corpus, loss map, human linguistic evaluation. |
| P2 SCALE-12 | Moderate corpus CPU/IO benchmark and storage estimation | 100/1k/10k synthetic metadata, real sample throughput, LRU/FTS tests, migration threshold by measured usage. |
| P2 SOURCE-13 | Broaden sources across Thai/Burmese/Cambodian and Sri Lankan collections | individual source rights and separate language/script category, catalogue provenance. No scraping permissions assumed. |
| P3 MSI-14 | Multispectral analysis only if lawful bands/capture metadata and reference available | registration and spectrum-specific validation; no artificial spectral detail as evidence. |
| P3 SEARCH-15 | Optional vector/GraphRAG and external read-only endpoint | comparative grounding+precision baseline, rights filtering and authenticated review, no paid dependency. |
| P3 SCHOLAR-16 | Invite real qualified external collaborators only with owner approval | documented consent, expertise, defined review protocol; no claim of peer-review until real participation. |

Stop conditions: provenance failure, uncertain rights, reviewer conflict, unsupported source lineage, private data exposure risk or test failure. Preserve meaningful findings even if no lawful next corpus. No default paid infrastructure, no automated public promotion or existing schedule alteration.

## Review revision — 31 December 2026
IR01–06 design-resolved but implementation verification distinct. P1 IR07–11 measured work remains, IR12 optional future integration. Genuine rights, reviewer and actual correspondence block real validation not synthetic code.

OCR-5 feasibility partially complete: 64 printed synthetic recognitions and twelve unscored separate historical smoke trials. REF-3 independent gold remains unresolved; obtain rights-cleared source-specific folio images and independent palaeographic adjudication, use manuscript-disjoint held split, readable-coverage/unknown spans and precise CER/WER. No historical certification or automatic training. See docs/21-sinhala-ocr-baseline.md.
