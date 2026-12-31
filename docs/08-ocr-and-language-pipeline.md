# 08 — OCR, HTR, and language pipeline

**Draft engineering design.** See 02 for source research, 13 for evaluation protocol.

```mermaid
flowchart TD
 A[Immutable licensed source image + checksum] --> B[Quality and orientation candidates]
 B --> C[Raw and reversible derived images]
 C --> D[Regions, line baselines, reading order]
 D --> E[Tesseract/Kraken candidate recognition]
 E --> F[Uncertainty + alternatives, no silent correction]
 F --> G[Independent human diplomatic transcription]
 G --> H[Versioned normalized/search keys]
 H --> I[Alignment candidates; separate reviewer approval]
 I --> J[Approved evidence export]
```

## Provenance and pre-processing

- Ingest only a manifest-approved item with explicit permitted operations (read, crop, train, publish) and rights evidence. Original verified bytes unmodified, SHA-256, mime, pixel width/height, orientation, source URL/item/IIIF canvas, date, rights snapshot, source request/HTTP metadata. No arbitrary URL fetch; enforce allowed origins, bounded sizes, and content validation.
- Preserve original image coordinates, EXIF orientation transform and source fingerprint. Each derived image has parent hash, algorithm/version/params, affine matrix or displacement map and inverse, output hash; preserve raw image link. Always inspect original pixels in reviewer UI. Do not rotate silently because direction/side uncertain.
- Baseline ablation: source RGB; original grayscale luminance; channel-specific contrast or CLAHE; deskew using Hough/projection estimates with bounded angles; Sauvola/adaptive threshold; optional geometric dewarping only if a validated inverse coordinate map and quality benefit. Avoid blind denoising: thin al-lakuna or vowel strokes may be erased. Compare line slicing, erosion/dilation variants only on training/dev. Never destructive crop binding holes or edges by default.
- Quality flags: focus/blur, shadow, low contrast, damage, clipping, binding holes, folded leaf, warped lines, facing folios, uncertain reading direction; store computed measurements and reviewer labels, not invented corrections.
- Segmentation controls: sparse connected components and horizontal projection baseline with robust seam following; compare Kraken trainable baseline segmentation; Paddle detection optionally. Record region type (main text, marginal note, ornament, leaf number, binding hole, damage, unidentified), polygon in source pixels, reading order, line ID. Manual corrections versioned and auditable; baseline polygons support curved line text. Use PAGE XML/ALTO interchange; map back to immutable source.
- Candidate OCR interface takes only crop + engine/revision/config; no edition text or neighbouring expected answer during first reading, avoiding canonical target leakage. Run local CPU Tesseract sin printed single-line baseline and separate layout mode, compare Kraken after training data rights/reviewer, optionally Sinhala TrOCR challenger once weights rights resolved. If script Pāli in Roman, separate model/config; if unknown language, output script hypothesis + unknown, not automatic translation.
- Return exact emitted string, token/lattice alternatives where available, model confidence type, uncertain spans/geometry, runtime, seed, CPU/GPU/version and hash. A raw confidence is not calibrated probability; model disagreement and image quality generate review priorities. Never spell-correct or reconstruct missing words during OCR. If separate dictionary-assisted suggestion used, keep its revision, evidence span, model/prompt and output hash separately, never overwrite.

## Layered Unicode/text design

Record `script` independently (Sinh, Latn, etc.) and `language` independently (pi, si, sa, und); optional composite tags pi-Sinh, pi-Latn, si-Sinh. Script ID only if enough pixels; human confirms language for ambiguous and mixed lines. A single folio can contain more than one language or hand. Printed editions, translation, commentary and exposition are distinct relation/layer values; do not map same script to same language or same doctrinal interpretation.

1. **Diplomatic**: exact source-observed reading including visible line breaks, punctuation, historical orthography, archaic signs, letter joins, uncertain characters with structured annotations. Text may be Unicode plus glyph/gaiji identifiers and note when not representable; retain exact source crop. Preserve UTF-8 bytes, compute hash, no normalized overwrite. Use explicit tags/polygon spans to distinguish intentional omission, damage, illegibility, gap, uncertain expansion, or illegible sign.
2. **Normalized**: separately derived version with explicit NFC, normalization policy revision, source-to-derived span map, and editorial changes separately labelled. No universal NFKC, modern spelling, removal of virama/al-lakuna, ZWJ, niggahīta or diacritics. NFC canonical equivalence is not permission to edit raw; NFC can change encoded sequence count.
3. **Transliteration**: deterministic mapping version and exceptions. Test Sinhala-script Pāli round trips and Roman variants ṃ vs ṁ; loss map records ambiguity/combining order/archaic signs that cannot round trip. No transliteration treated as translation. Preserve original Pāli and displayed codepoint distinction even if folded search key joins variants.
4. **Search key**: optional case-fold, grapheme/diacritic-insensitive alias or transliteration expansion, character n-grams. Match offsets through map to diplomatic text; never generate authoritative reading from search key.
5. **Editorial emendation**: a separate proposal with source references, rationale and independent review. Preserve machine, first human and corrected versions concurrently; no overwrite.

Example *synthetic only* JSON (not a real manuscript):

```json
{
  "fixture_id": "synthetic-example-001",
  "source_kind": "synthetic",
  "script": "Sinh",
  "language": "pi",
  "diplomatic": "ධම්ම",
  "normalization": {"policy": "nfc-v1", "derived": "ධම්ම"},
  "transliteration": {"scheme": "pali-roman-v1", "derived": "dhamma", "losses": []},
  "review_state": "machine_candidate",
  "publish_as_historical": false
}
```

Unicode references in 02. Tests cover Sinhala consonant–al-lakuna–ZWJ ordering, decomposed vowels, ligatures, preserved non-ASCII serialization, punctuation and grapheme segmentation. Compare raw code-point and grapheme CER separately; do not use fuzzy matching to certify diplomatic correctness.

## Human workflow and pipeline API

Stage state: received → permission checked → image derived → candidate segmentation → human/verified segmentation → OCR candidate → independent diplomatic review → adjudicated reading → normalized derived → alignment candidate → independent alignment/variant review → release-eligible. Every state stores immutable event, actor, version, parent hashes; uncertain stays held. Failed step replays by idempotency key (source hash + region + algorithm/model hash + params), never overwrites earlier results. Local queue persists status transactionally; restart resumes incomplete jobs, not duplicates. No fully autonomous model approval.

Human reviewer sees raw crop and suggested transcription only; initial reading blind to reference for selected ground truth. Independent second review on difficult subset or all disputed passages; adjudication records both positions plus final disposition. Show confidence provenance and disallow collapsing uncertainty into normal text. For restricted sources local-only private workspaces and no model APIs/cross-project logs.

Deliverable: source and crop receipt, approved human text or explicit abstention; no licensed raw images in Git unless explicitly permitted. Example source image rights, derived region, and approved reading receipt are separate linked IDs.

## Review revision — 31 December 2026
IR03/04/07: use normative layers 07, half-open codepoint span and mixed language/script. First feasibility 20–50 independently double-read lines only if actual reader/rights; 50–100/stratum and 12–24 sides later with manuscript-disjoint split. Installed Tesseract languages eng/osd only; Sinhala sin absent, return unavailable not fake text. Synthetic engine exercise Roman/eng only, no HTR or real accuracy inference.
