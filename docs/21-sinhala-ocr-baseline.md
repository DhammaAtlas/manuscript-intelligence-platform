# Sinhala OCR feasibility and held benchmark design — 31 December 2026

**Outcome:** local CPU recognition is feasible and all 76 instrumented processes completed. Synthetic print is recognized well in this tiny controlled test. The actual palm-leaf scans are NOT validated OCR and cannot be admitted to the corpus. No source corpus, manuscript claim, graph or public site was modified. No paid service, external OCR upload, historical transcription, training, or image publication. Source imagery: exact previously approved private MVP blobs. Model files are only held in isolated temporary scratch.

## Model and licence receipts

Official documentation: https://tesseract-ocr.github.io/tessdoc/Data-Files ; https://tesseract-ocr.github.io/tessdoc/Data-Files-in-tessdata_fast ; https://tesseract-ocr.github.io/tessdoc/Data-Files-in-tessdata_best . Official upstream README and LICENSE at exact tag 4.1.0 commit for each model were independently retrieved before model bytes; both authorize data under Apache-2.0. The annotated tag was resolved via official GitHub REST git/ref/tags/4.1.0 and git/tags/<tag-object> APIs, not branch HEAD. Best tag object f0c187c74d3038e6d135fd080e30909af350eae0; Fast a8ba5063ab8013372a20e300da0c97ee46b92b07. Both internally identify version 4.00.00alpha:sin:synth20170629 (combine_tessdata -d). Local use only; model licence is not a statement of training data clearance or permission to redistribute manuscript images.

| Model | Immutable commit | Item | UTC retrieved | Bytes | SHA-256 | Official source |
|---|---|---|---|---:|---|---|
| tessdata_best | e2aad9b983032bb1beff9133104a67cdbb87ca4d | README.md | 2026-12-31T14:16:45.409976+00:00 | 470 | 08c87523fb799c5bae6380f6ffa1a823494ab78f63906d7255dddd7671f94a5f | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/e2aad9b983032bb1beff9133104a67cdbb87ca4d/README.md) |
| tessdata_best | e2aad9b983032bb1beff9133104a67cdbb87ca4d | LICENSE | 2026-12-31T14:16:45.387843+00:00 | 10173 | a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9 | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/e2aad9b983032bb1beff9133104a67cdbb87ca4d/LICENSE) |
| tessdata_fast | 65727574dfcd264acbb0c3e07860e4e9e9b22185 | README.md | 2026-12-31T14:16:45.388119+00:00 | 3955 | 5196105c05ef1eb4b690878ab01629f8638e4eb96202787cde345ec5bb1031a5 | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/65727574dfcd264acbb0c3e07860e4e9e9b22185/README.md) |
| tessdata_fast | 65727574dfcd264acbb0c3e07860e4e9e9b22185 | LICENSE | 2026-12-31T14:16:45.380161+00:00 | 11358 | cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30 | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/65727574dfcd264acbb0c3e07860e4e9e9b22185/LICENSE) |
| tessdata_best | e2aad9b983032bb1beff9133104a67cdbb87ca4d | sin.traineddata | 2026-12-31T14:16:54.466567+00:00 | 8282713 | 1d95b36e935c8c12cc890684fad15bd3ad8d904c3a6ffa2fccb81658eabd8454 | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/e2aad9b983032bb1beff9133104a67cdbb87ca4d/sin.traineddata) |
| tessdata_fast | 65727574dfcd264acbb0c3e07860e4e9e9b22185 | sin.traineddata | 2026-12-31T14:16:54.423592+00:00 | 1727413 | bc75c6df2375a30c9f7e759fa7d4b58ae3ecf9ce72668a702d01acb13e551422 | [source](https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/65727574dfcd264acbb0c3e07860e4e9e9b22185/sin.traineddata) |

- Tesseract engine 5.5.0, leptonica 1.84.1, local executable SHA-256 74b76a5b994adcc18be362bf64ed5118082b2401d5d9a35242e92fc4c62e2b4b. One OMP thread, subprocess elapsed includes loading model; this is a CPU microbenchmark, not site end-to-end. Local environment reports AVX512BW/AVX512F capabilities. Pillow 13.0.0, RAQM shaping available and explicitly enabled.
- Noto Sans Sinhala Regular v2.001 SHA 31f83eec724a27779d1434afc84beabee239c0ff77dc8d04bee9f49c60b23fdd; Noto Serif Sinhala v2.002 SHA c124f62c75ab6829e49ff46fb56ceda7ee18f99b8f90740fab5e27b605eeb193. Both embedded font metadata identify Google 2016 and SIL OFL 1.1. Printed glyph sample visually inspected, conjunct rendering intact.
- OCR runner SHA 938d23ad8bb3e324b4a684363b1e1f4cc8455192438b555a92328c347dd23b26. Tesseract TSV config SHA 59d079bb75d8b3d7c839a3564580cb559e362c93a9d70f234e421c0c3e767e04. First apparatus pass had invalid TSV configuration (custom tessdata path omitted installed TSV config); plain text was parsed as empty rows, so every initial CER was spurious. Explicit absolute configuration and strict TSV header assertion corrected this; reran identical predetermined cases, invalid pass excluded entirely.

## Synthetic modern Sinhala print controls

8 original artificial modern Sinhala sentences (not historical editions), split 4 development sentences and 4 held sentences before execution. Each rendered with two Sinhala fonts using RAQM to grayscale PNG at 48px and downsampled to 24px with Gaussian blur radius 0.55. Both pinned models run on the exact 32 images, 64 recognitions. PSM7 line mode, LSTM OEM1, no retraining. Ground truth is authored fixture text, not expert manuscript gold. NFC normalization and whitespace collapsing only; no removal of punctuation/joiners or Sinhala marks. CER = sum Levenshtein code-point edits / sum reference code points including inter-word spaces; WER = analogous white-space token edits/reference tokens. Scores should not be reported as general Sinhala OCR performance. Repeated font/quality and model renditions are paired, not 64 independent sentences.

| Model | Quality | Split | Recognitions | Char edits / ref chars | CER | Word edits / ref words | WER | Median wall ms |
|---|---|---|---:|---|---:|---|---:|---:|
| tessdata_best | clean48 | development | 8 | 2/256 | 0.78% | 2/44 | 4.55% | 79.56 |
| tessdata_fast | clean48 | development | 8 | 2/256 | 0.78% | 2/44 | 4.55% | 48.25 |
| tessdata_best | lowres24blur | development | 8 | 2/256 | 0.78% | 2/44 | 4.55% | 63.19 |
| tessdata_fast | lowres24blur | development | 8 | 2/256 | 0.78% | 2/44 | 4.55% | 43.05 |
| tessdata_best | clean48 | held | 8 | 8/354 | 2.26% | 8/52 | 15.38% | 93.61 |
| tessdata_fast | clean48 | held | 8 | 8/354 | 2.26% | 8/52 | 15.38% | 58.83 |
| tessdata_best | lowres24blur | held | 8 | 8/354 | 2.26% | 8/52 | 15.38% | 80.17 |
| tessdata_fast | lowres24blur | held | 8 | 8/354 | 2.26% | 8/52 | 15.38% | 49.71 |

- 64/64 nonempty valid instrumented printed controls; median across recognitions of mean word confidence 96.4225. Fast/best output hash identical on every one of the 32 input images. Held CER 2.26% (8/354), WER 15.38% (8/52) per quality/model. Fast is 1.59× on median held clean line, 1.61× blurred line; only this specific microbenchmark, no claim of broader accuracy parity or speed. Tiny fixture designed to establish integration readiness, not choose final model.

## Historical smoke checks (unscored, not a benchmark of accuracy)

Source provenance and lawful acquisition established in source-manifest.json; SHA verified in private MVP local blobs before each processing. OPenn ASU3970/ASU4006 provider PDM, metadata CC BY4.0; both original manuscripts held Arizona State University Libraries, digitized through Penn / OPenn. Pāli in Sinhala script (ASU4006 script candidate requires human review). Wellcome WS143 CC BY4.0, Sinhala sannaya, one 760px derivative. Grayscale original and autocontrast cutoff 2 plus 2× Lanczos resize as separate diagnostic arms, PSM6 block mode, no line separation, no raw transcript retained. Native resolution is 1800×587, 1800×540, 760×190 respectively. Upscaling cannot restore detail. These smoke checks must not make OCR outputs public or certify line contents.

| Witness | Model | Variant | Candidate chars | Candidate tokens | Mean word confidence | Wall ms | Accuracy |
|---|---|---|---:|---:|---:|---:|---|
| asu3970 | tessdata_best | original_grayscale | 50 | 17 | 25.267 | 183.6 | no gold; unscored |
| asu3970 | tessdata_fast | original_grayscale | 55 | 19 | 25.439 | 130.75 | no gold; unscored |
| asu3970 | tessdata_best | autocontrast_upscale2 | 6209 | 212 | 25.739 | 3923.45 | no gold; unscored |
| asu3970 | tessdata_fast | autocontrast_upscale2 | 5061 | 267 | 27.799 | 2758.92 | no gold; unscored |
| asu4006 | tessdata_best | original_grayscale | 0 | 0 | n/a | 58.92 | no gold; unscored |
| asu4006 | tessdata_fast | original_grayscale | 0 | 0 | n/a | 70.65 | no gold; unscored |
| asu4006 | tessdata_best | autocontrast_upscale2 | 1644 | 61 | 21.539 | 1197.11 | no gold; unscored |
| asu4006 | tessdata_fast | autocontrast_upscale2 | 1506 | 69 | 27.751 | 922.09 | no gold; unscored |
| wellcome-ws143 | tessdata_best | original_grayscale | 1 | 1 | 5.235 | 70.76 | no gold; unscored |
| wellcome-ws143 | tessdata_fast | original_grayscale | 11 | 2 | 26.889 | 49.95 | no gold; unscored |
| wellcome-ws143 | tessdata_best | autocontrast_upscale2 | 0 | 0 | n/a | 42.45 | no gold; unscored |
| wellcome-ws143 | tessdata_fast | autocontrast_upscale2 | 0 | 0 | n/a | 29.69 | no gold; unscored |

- 12/12 completed; four empty outputs, remaining median mean word confidence 25.589, compared with 96.4225 synthetic. This is not accuracy or calibrated certainty. ASU3970 upscaled output had 6,209 best / 5,061 fast candidate code points, far beyond a useful confidence-based success indicator. No proof that upscaling improves historical CER/WER; likely substantial recognition noise and multi-leaf layout error. Neither model yields admissible historical transcription. Raw recognized text discarded; source/image/output hashes, counts and timings only in metrics JSON.

## Proposed next held source-specific CER/WER benchmark (not yet executed)

1. Freeze source versions/rights before acquiring additional images: 2–4 individually identified folio views per OPenn witness (prefer approved archival-resolution masters if 1800px Web derivs visibly inadequate); one higher resolution CC BY Wellcome WS143 image. Keep sample by institution, item, folio, side, language/script and derivative licence. No bulk acquisition; never mix Sinhala paraphrase into Pāli witness or substitute printed BJT for gold. Only rights-cleared printed Sinhala control documents (e.g., original generated print, then an explicitly reusable old printed Sinhala edition separately) with exact file/page and hash.
2. Independently segment and transcribe 12–20 lines per OPenn witness, 4–8 legible WS143 lines subject to actual page, and at least 20 lines of rights-cleared printed Sinhala with comparable character counts. No made-up labels; use actual reviewed image regions with original bbox/coordinate transform, transcript uncertainty markers, and immutable raw image SHA. Book/folio-level split, e.g. 1 development folio and 1 held folio per witness; if unavailable keep witness evaluation unscored. Cross-witness overlap alignment separate from OCR; no guessed transliteration.
3. Two human palaeography/Sinhala/Pāli reviewers independently record diplomatic readings from image **without** seeing model output; adjudicate disagreements with explicit unresolved markers. Store reviewer-specific transcription digests, annotation chronology and agreed adjudication. Freeze held data before optimizing segmentation/preprocessing. Exclude uncertain character spans from scored denominator with explicit denominator/coverage, and report all-line abstentions separately; never silently discard difficult rows. Track inter-reviewer agreement (code-point CER between readable agreed spans, plus span count) rather than force agreement. No model confidence substituted for independent gold.
4. Compare unchanged fast and best model and raw, deskewed, conservative contrast/segmentation, and optional adaptive threshold candidates on same source-specific held lines. Fixed original bbox coordinates, per-step hashes, no train/test folio leakage. Report micro CER/WER per source and aggregate only with clear strata, full counts (edits/denominators), readable coverage, no-output rate, confidence calibration error, latency and 95% bootstrap intervals by folio (small n caveat). For classical Pāli without clear spaces, CER and grapheme-cluster CER prioritized; whitespace WER only if diplomatic transcription specifies same segmentation. No generic OCR accuracy promise.
5. Success gate: first establish true gold and repeatability; train no models unless separately approved and lawful. Adopt preprocessing only after clear held improvement with no increase in confidently wrong outputs, no lost visual information or coverage decline. Preserve originals and provenance; generated OCR always candidate/review_required, verified only through independent adjudication. If neither model succeeds, consider a dedicated HTR approach such as locally trained Kraken/eScriptorium after licence, data, compute and evaluator review.

## Decisions and considered alternatives

- MODEL-01: pinned small tessdata_fast and heavier best rather than unversioned default/package download. Cost near zero; comparable exact versions and same local engine, 4.8× model size difference. Fast is baseline only, best remains comparator; model size/latency not accuracy proxy.
- MODEL-02: RAQM-shaped artificial print fixture vs borrowed copyrighted texts and unreviewed manuscripts as ground truth. Artificial test reproducible/legally safe but tiny and unrealistically clean; independent real gold required.
- MODEL-03: preserve strict NFC codepoint metric including joiners vs convenience normalization that could hide actual Sinhala orthographic errors; add grapheme metric as secondary, never overwrite original.
- MODEL-04: historical diagnostics as no-gold/unscored rather than reporting confidence as accuracy or manufacturing human annotations. Candidate outputs reveal domain mismatch; genuine paleographic annotations are bottleneck.
- MODEL-05: keep image handling read-only and derived pixel variants temporary vs bulk publicly exposed OCR corpus; explicit release approval and human evidence gate required.

Artifacts: docs/sinhala-ocr-baseline-metrics.json (quote-free per-run metrics plus grouped synthetic stats); config/ocr-model-receipts.json (6 pinned HTTP receipts). No recognized historical text or images embedded.

## Code candidate

The standalone source-only benchmark is mip.ocr_benchmark; it accepts only generated artificial fixtures and checks immutable model/rights/font/TSV bytes before CPU invocation. Generic ledger OCR is held until model provenance can be bound within the ledger (including legacy unpinned Roman). Earlier temporary implementation reproduced 64/64 synthetic image and output hashes, then cloud executor disconnected; reconstructed source candidate passed all 43 local offline tests and exact optional CPU replay on candidate tree f013277e74d6f9eee447c15c2ca510abc60bba1f before documentation-only update: 64/64 image and output hashes matched the original independent research. Held CER8/354 and WER8/52, no empty output. Held clean median fast64 ms, best98.5 ms; blur fast54.5 ms, best87 ms. Model pins restored with exact rights hashes. Relative workspace path was correctly held before any inference, then explicit absolute private directories passed. Replay metrics SHA 62c1a8e242e4b8943807655c4ff50cdb6724b013aba348fa416d23a28952fdcf. Historical inference/certification remains prohibited.
