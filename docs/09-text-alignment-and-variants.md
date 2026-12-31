# 09 — Text alignment, collation, and variant detection

**Phase 0 design proposal**; only approved source readings may become verified variants. See 02 for reference research, TEI P5 and IIIF.

## Representation

A witness is a physical or edition-specific textual source, not an inferred place/time/author. Each region links immutable canvas/leaf side and polygon, text version, script and language, exact bytes and scope (canonical text, commentary, translation, exposition). A canonical anchor is a separate external reference, independently verified against its pinned corpus. Preserve stable IDs independent of normalized text and mutable display titles. A reading may span multiple lines/folios; support explicit lists of native coordinates rather than pretending one line corresponds to one passage.

Model `passage_alignment` as versioned lists of source-reading spans and target-reading spans: 1:1, 1:N, N:1, N:M, missing/unknown. Each side has witness_id, reading_id and version, begin/end offsets in diplomatic text (codepoint convention documented), image region IDs and checksums. The candidate exposes method/version/score, translit and normalization policy, matched/unmatched portions and competing alternatives. Verified only via independent reviewer. Do not infer absent text from a scan gap or lack of catalogue access.

## Algorithm (deterministic first)

1. Construct a local index over approved normalized tokens and character/grapheme n-grams (Pāli script-preserving and reversible Roman Pāli derived keys). Retrieve top N plausible segments by BM25/Jaccard/weighted n-gram edit match. Corpus/book/type filters before search. Never equate Pāli–Sinhala translations by token equality; translate/semantic candidate retrieval is a separate experimental route with lower trust.
2. Align neighbouring passage sequences monotonically using weighted edit/dynamic programming with explicit gap penalties and block merge/split transitions (1:1, 1:2, 2:1, up to small 2:2 window). Candidate evidence includes exact normalized and diplomatic spans via reversible mapping. Anchor by explicit witness heading/known canonical IDs if actually observed. Tie candidates remain ambiguous, no guessed choice.
3. Detect transposed blocks separately (n-gram anchor discontinuities + human review), not by forcibly reordering witness text. Introduce larger windows only if actual alignment failures justify. Avoid cross-volume all-pairs O(n²); indexed retrieval narrows candidate blocks and banded DP costs O(window × band) where monotonic assumption reasonable. Whole-witness alignment not guaranteed when repeats heavily overlap.
4. Use token or grapheme-level alignment for within-passage comparison. Classify machine suggestions into insertion, deletion, substitution, transposition, word division/punctuation, orthographic difference by explicit mapping policy, damaged/unreadable, abbreviation, or unmatched. Unknown remains unknown. No claim a difference is doctrinal until qualified independent researcher approves a rationale.
5. For multi-witness apparatus compare small matched sets using CollateX as a secondary challenger. Preserve alignment graph source span ids, no automatic majority-vote original/base text. A chosen edition is a **comparison baseline**, not necessarily oldest/original. Add `editorial_hypothesis` distinct from verified observable difference.
6. Cross-language parallel retrieval may use metadata/known references/lexical index plus optional multilingual embedding evaluation, but cannot certify a translation or variant. No external VLM/LLM APIs without user and source permission. Prefer exact source retrieval/quoted context over generative GraphRAG; explicit approved exports allow graph links later.

## Taxonomy, certainty, and TEI

| Kind | Example synthetic observation | Handling |
|---|---|---|
| Orthographic | equivalent modern Roman diacritic normalization | Preserve raw both; label normalization rule, not contradiction |
| Substantive candidate | differing known words or a confirmed insertion | Human assesses sense, lineage, scribal error possibility |
| Physical gap | damaged or missing folio | explicit unknown, not an omission/stemmatic evidence |
| Abbreviation | abbreviation symbol or repeated recitation | no expansion until human evidence, separate expansion |
| Translation difference | words in Pāli vs Sinhala translation | parallel translation relations, not witness-level textual variant |
| Interpretive difference | commentary discussion vs canonical passage | explicitly separate evidence category, not scribal variant |

TEI subset: source description with witness list and shelfmarks; `facsimile/surface/zone` referencing image coordinate system; transcription with `lb`, `unclear`, `gap`, `supplied` (only editorial rationale), `choice/orig/reg` where appropriate; `app/rdg` and optional `lem` only if recorded editorial base. `wit`, `resp`, `cert` and stable links to underlying evidence records. Avoid pretending TEI itself guarantees truth. Schema pin/ODD and Relax NG validation plus semantic check of IDREFs, coordinate consistency and permission boundaries. Export apparatus only when relevant reviewed spans are available; unknown fragment status clearly visible. Round-trip import/export tests use synthetic fixture only.

TEI and IIIF rights references in 02; IIIF annotation target uses region selector (e.g. fragment xywh for rectangle, SVG polygon where shape needed) in source canvas, not arbitrary derived pixels. Viewer highlights both witness images simultaneously. For rights restricted item only metadata/reference, no asset/export of text without permission.

## Example decision criteria

A comparison asserts exactly: on selected witness span W1, approved human reading X; on W2 approved human reading Y; aligned span version IDs; differences classified by reviewer Q, not inferred provenance or original author. Both original hashes and independent approvals required. If adjudication unresolved, show alternative readings as candidate only. BJT canonical sutta ref used as read-only link, never joined as amendment to existing Tipiṭaka graph.

## Acceptance checks

- Deterministically replay every offset/normalization mapping and cite original region; exact hash mutation fails.
- Known synthetic split/merge/transposition/damage cases preserve exact source, never silently fabricate equal-length rows.
- Held or uncertain records, including incompatible rights, cannot be exported as verified.
- Report passage alignment Precision/Recall/F1 and variant P/R/F1 by type (not one aggregate), independent reviewed gold set; see 13.

## Review revision — 31 December 2026
IR02/08: Mahābodhivaṃsa is a chronicle, not presumed canonical root text. WS143 Sinhala paraphrase is distinct. Two folios may be one image but matching numbering does not prove parallel. First comparison synthetic known ordered range; actual correspondence and variants held independently. Damage/missing unknown, not inferred omission.
