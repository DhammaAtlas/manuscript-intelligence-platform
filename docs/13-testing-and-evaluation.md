# 13 — Testing and evaluation protocol

**Pre-registered proposal, not executed measurements**. Establish stratified baselines before numeric release performance thresholds; require provenance and permission invariants now. Review and freeze datasets prior to comparisons.

## Datasets and split

- D0 synthetic: render original/public-domain short Pāli/Sinhala tokens using locally permitted fonts, distorted/blurred/warped and occluded synthetic pages with known polygons, separate explicit synthetic tags. Generated rows test Unicode, line coordinates, missing text and split/merge. Not proxy for manuscript accuracy.
- D1 modern control: selected SinOCR printed and hand subsets (CC BY 4.0 per authors, check individual manifest and source provenance; split by writer/form and source), plus pinned independently sourced permissively licensed printed Roman/Sinhala-script Pāli lines. Hold data if weight/reuse license uncertain.
- D2 historical pilot: target 12–24 folio sides spanning several distinct manuscripts/hands where licensed; sample about 50–100 lines per intended script-language-difficulty stratum if feasible. At least 2 distinct manuscripts per target language for train/dev vs held-out test, preferably more; if unavailable, clearly label within-witness evaluation and avoid generalization claim. Include low/medium/high quality, holes, damage, modern scan vs microfilm, unusual paleographic orthography. Do not assert class or target counts achieved until inventoried.
- D3 alignment/variant gold: selected approved passages representing 1:1, 1:N, N:1, N:M, repeated formulas, no-match, transposition, true omission vs unknown gap, noisy OCR. At least 2 independent physical witnesses plus one edition if permitted. Synthetic fixtures cannot substitute for real variant scholarship; hold cross-language cases separately.
- Assign entire manuscripts/physical object or writer/provenance group to train/dev/test; dedupe exact hashes and near-duplicate derivatives. No same image crop or repeated print synthetic render across splits. Save immutable dataset manifest hashes, license permissions, exact image/line IDs and split assignments then lock. Treat same text across different witnesses carefully: leave some passages unseen to quantify memorization. Keep canonical comparison texts hidden to baseline first-reading HTR and reviewer reference set.

## Gold annotation

Independent competent Sinhala/Pāli readers annotate line polygons and diplomatic text; blind first transcription to model output and compared canonical text for gold subset. Separate reader IDs and confidence; adjudicate disagreements independently with source image and notes. Tag fully legible, partly legible, unreadable/damaged. Preserve unreadable spans rather than treating inferred reference text as visual truth. Report unresolved denominator and scored/total coverage. Inter-reviewer pairwise CER/variant agreement (and Cohen's kappa for categorical review states if adequate sample) with raw confusion/denominator; a consensus is not proof of historical date/origin.

## Benchmark matrix (CPU-first)

| Test | Alternatives | Isolation |
|---|---|---|
| Preprocessing | RGB/gray raw, deskew, CLAHE, adaptive threshold, optional dewarp | Same fixed OCR engine and gold regions, dev-only tuning, identical test split |
| Layout | projection+components/seam, Kraken trainable, optional Paddle detection | Compare predicted polygons to hand labels, reading order; recognizer fixed separately |
| Recognition | Tesseract sin fast/best line mode, Kraken CPU HTR, if licensed Sinhala TrOCR; Roman Pāli control | Use same gold crops first; then automatic segmentation for end-to-end; disable dictionary/reference leakage |
| Alignment | Exact title/anchor + lexical retrieval v n-gram + DP v CollateX multi-witness | Frozen approved text and annotation, explicit negative examples |
| Optional VLM | Local model with locked prompt and source rights; no reference text | Score hallucinations/false-confident changes and compute cost separately; not MVP gate |

Every run manifest fixes software/model/tokenizer version/hash, hardware CPU cores/RAM/OS, model seed and decoding params, threads and device, config hashes, dataset manifest, timestamp, resource sampling method. Store exact machine output, never auto-repaired by reference or gloss. Report failures (timeouts, out-of-memory, invalid UTF-8) in denominator. Use fixed dev-selected configs for untouched held-out test. Two repeated runs evaluate determinism; cold vs warm time, model load separate from per-page. Model scores are not calibrated evidence.

## Metric definitions and outputs

- **CER** = sum(insertions + deletions + substitutions) / sum gold code points (micro-average). Also macro per line/document, NFC-derived CER and UAX #29 extended grapheme CER, whitespace policy explicit. Do not floor CER at 100%; empty gold line handling separate. Preserve joiner/virama and diacritic errors in diplomatic score.
- **WER** = analogous Levenshtein over documented tokens; Sinhala/Pāli whitespace and word-division ambiguity means report tokens and policy, not compare blindly. Character and word scores not interchangeable.
- **Layout** IoU matching with pre-registered threshold and one-to-one Hungarian/greedy policy; precision/recall/F1 and split/merge error rates, reading-order pair inversions. Also report coverage of omitted/border text. Distinguish line segmentation-only from end-to-end.
- **Alignment** precision = correct reviewed correspondences / proposed correspondences, recall = matched gold correspondences / gold positives; include no-match decisions and ambiguous-review fraction. Matching tolerance and many-to-many unit agreed before score. Report exact-span and relaxed-overlap scores separately; no matching threshold retuning on test.
- **Variants** precision/recall/F1 by insertion/deletion/substitution/transposition/orthography/damage + ambiguous unresolved categories; count false assertion of absence/damage as omission as serious error. Different translation is not textual variant.
- **Confidence and abstention**: report fraction of readable lines emitted vs withheld, error by confidence bins where model scores available, false-confident rate on fixed acceptance threshold; evaluate selective CER vs coverage curve. Never advertise "100% accurate" by excluding difficult lines. Calibration only on dev, independent test. 
- **Provenance completeness and citation validity**: valid exact witness refs/expected hashes, original coordinates resolvable, schema/links all valid, affirmative rights for release and reviewer separation. Hard target 100% for exported items; no missing hashes, zero prohibited assets, zero self-approval, zero unreviewed candidate exported. Evidence strength not equivalent to truth.
- Processing time and cost per folio side: cold load ms, median/p95 job time (CPU threads pinned), RSS peak MB, failures, total human review seconds/corrections per line. Cost = wall clock × measured/assumed watts × tariff plus storage and reviewer time, explicitly report estimates. Cloud fees $0 in MVP only because not provisioned, not because all future workloads free.
- Uncertainty: bootstrap by manuscript/writer group (not line IID) CI on paired differences to avoid exaggerated sample size; small groups return descriptive statistics and caveat. Show per-difficulty and per-language/script performance, not only mean.

## Hard automated tests

| Category | Examples |
|---|---|
| Provenance | source byte/coordinate/hash mutation fails, duplicate source versions distinguished, no synthetic source historical status |
| Unicode | raw UTF-8 unchanged, NFC derived deterministic, Sinhala joiners preserved, reversible map and known losses |
| Pipeline | idempotent retry, interrupt/resume, atomic artifact writes, checksum before pointer update, no network on fixture tests |
| Rights/privacy | forbidden source rejected, public build excludes restricted original/derived images/training data, Waharaka private data unreferenced, no secrets/PII |
| Review | machine cannot approve; different reviewer; superseding correction lineage; held outputs show uncertainty |
| Alignment | explicit 1:N ranges, repeated ambiguous formula, no fake padding, mismatched source block held |
| Interchange | TEI/PAGE schema validation and source-link roundtrip, safe XML parsing |
| UI | 1440/390, Sinhala/Pāli legibility, keyboard/zoom, no overlap, no candidate mistaken as approved |
| Security | path traversal, EXIF/oversized image, spoofed URLs, XML external entity, accidental secrets in export, permission deny by default |

Run tiny pinned synthetic suite in CI on every PR, deterministic fixture tests offline; release tests require independently approved actual licensed corpus manifest and reviewer report. Live hosting validation only after approved release and separate legal gate. Do not set numeric CER/F1 pass target before documented baseline/difficulty; choose release threshold and reviewed/abstained coverage jointly with scholar after D2 experiments. No results invented.

## Review revision — 31 December 2026
IR07: separate synthetic plumbing from feasibility 20–50 independent double-read real lines and larger held-out 50–100/stratum, 12–24 sides. On independently readable gold failed OCR counts full deletion; unreadable excluded only by prior independent label and explicit coverage. CER codepoints primary, NFC/grapheme secondary, WER token rules, false confidence, p50/p95 runtime/RSS and correction min/page. No numeric accuracy threshold until baseline.
