# Evidence and provenance model

**Draft contract v0.1.** Relational SQLite records plus immutable blob storage, portable JSON export and TEI/IIIF mappings. Use UTC ISO-8601, UTF-8, source hashes SHA-256 lowercase hex; IDs opaque stable ASCII slugs/UUIDs, not inferred dates or canonical passage identities. `null` means unknown, not zero. No live evidence is represented in the example below.

## Normalized records (required fields unless marked optional)

| Table / entity | Essential fields and constraints |
|---|---|
| `collections` | collection_id, repository, catalog_url, access notes, policy_version |
| `objects` | object_id, collection_id, shelfmark, catalogue record source hash, title, material, script/language assertions with source, date {not_before,not_after,certainty,source_ref}, origin/provenance and uncertainty. Distinct physical object from textual work. |
| `witnesses` | witness_id, object_id, work/title and evidence_category (`canonical_witness`, `printed_canonical_edition`, `commentary`, `subcommentary`, `translation`, `paraphrase`, `later_exposition`, `unknown`), source assertions and optional edition_ref; one object may contain more than one witness |
| `rights_decisions` | decision_id, scoped asset/type/action (`view/download/process/derive/train/redistribute/text_export`), rights status (`allowed/denied/unknown`), licence URI/code, rights-holder assertion, conditions, citation of exact rights evidence, fetched date, reviewer and policy version. Catalogue terms separate from image/transcription rights; no implicit inheritance. |
| `assets` | asset_id, witness_id, source URL, acquisition timestamp, blob_sha256, bytes, mime, acquired width/height, orientation, manifest/canvas ID (optional), folio/page label including recto/verso and native order, rights decision IDs; distinct source and local opaque storage name |
| `derivatives` | deriv_id, parent_asset_or_derivative, blob_sha256, bytes, width/height, operations and exact parameters, input/output coordinate systems and 3x3 transform or explicit warp/inverse map artifact; code/model versions and run_id. No original overwrite. |
| `regions` | region_id, asset_id, source master geometry (`xywh_px` integers or polygon points), optional canvas geometry + explicit master→canvas mapping, region kind, reading_order, layout_result_id, uncertainty notes |
| `runs` | run_id, task/version, input IDs+hashes, config/code/model/tokenizer/prompt hashes/version (as applicable), engine name, CPU/GPU/runtime, UTC timestamp, state, outputs/no-output reason, timings/energy estimate. Saved prompt/output restricted if it includes source. |
| `reading_versions` | reading_id, version_id, region_id or ordered region spans, parent_version_id nullable, layer (`machine_candidate/diplomatic/normalized/emendation/translation`), language/script tags (`pi-Sinh`, `si-Sinh`, `pi-Latn`, `und`), codepoint sequence, source-text hash, grapheme uncertainty spans, mapping to predecessor, status, actor/run_id, timestamp. Preserve raw Unicode; derived NFC stored separately. |
| `alignments` | alignment_id/version, ordered left/right reading span lists, witness/version refs, optional edition ref+pin, candidate_method/run, `1:1/1:N/N:1/N:M/gap`, confidence score type, alternate candidates, reasons, status and review refs. Scope = text correspondence only. |
| `variants` | variant_id/version, alignment version, side span refs/raw readings (local), type (`orthographic/substitution/insertion/omission/transposition/missing/damaged/unclear/editorial/translation_difference/unknown`), normalized comparison, scoped note, uncertainty and review refs. `omission` only after genuine missing-in-text distinction from absent/damaged image. |
| `reviews` | immutable event_id, subject ID+version+exact digest, reviewer local ID and identity assurance, role, `accept/reject/correct/abstain/reopen/supersede`, rationale, UTC timestamp, parent event and optional adjudication. Cannot edit old version; correction creates child. |
| `exports` | release_id, schema_version, creation UTC, pinned inputs, exact file hashes/bytes, licence/allowed usage, approved subject versions+reviews, excluded counts/reasons, consumer_scope, revocation/supersession pointer. No unapproved body. |

States: candidate → in_review → approved/rejected/held; correction creates new candidate version; independently approved record may become superseded/revoked through new event. Rights revoked after complete export: mark tombstone/version superseded, remove locally served asset, preserve restricted audit metadata; cannot retract redistributed data, so do not release until rights verified. Reviewer cannot approve their own authored candidate and claimed local identity is not authenticated identity; enforce distinct actors and real authorized reviewer before public release. Release gate checks all references, current rights, review and pin; a hash proves bytes, not a reading's accuracy. For portable records use deterministic serialization version `utf8-sortedkeys-lf-v1` (Python JSON sorted keys, `ensure_ascii=False`, compact separators, terminal LF; only ints/strings/bool/null/list/map, no floats). Hash exact saved UTF-8 bytes, not reserializations from other tools unless codec verified. Media bytes independently hashed.

## Sample synthetic candidate contract

```json
{
  "schema_version": "0.1.0",
  "dataset_scope": "synthetic_fixture_not_historical",
  "witness_id": "demo-witness-a",
  "asset_id": "demo-img-a",
  "folio_label": "fixture-01r",
  "region": {"coordinate_space": "acquired_master_px", "xywh": [20,30,200,40]},
  "version_id": "demo-reading-1-v1",
  "language": "pi",
  "script": "Sinh",
  "layer": "machine_candidate",
  "text": "ධම්ම",
  "source_blob_sha256": null,
  "uncertainty": [{"offset_codepoint": [0,1], "status": "unclear", "reason": "synthetic demo only"}],
  "run_id": "demo-run-1",
  "status": "candidate",
  "review_ids": []
}
```

This illustrative contract is intentionally non-executable (null digest). The synthetic test harness must compute real fixture hashes before validation. Include span index unit (`unicode_codepoint_v1`) and segmenter version; visually grouped grapheme boundaries may differ. Sample alignment supports left `[regionA/v2 span0..10, regionB/v2 span0..4]`, right `[regionC/v3 span0..16]` with `cardinality=N:1`, explicit gaps and no fake row split. Change approval when either reading version changes; derived variant must be re-evaluated. Do not normalize uncertainty away.

## TEI/IIIF interoperability
Use TEI P5: `teiHeader/fileDesc/sourceDesc/msDesc` for object, `<listWit><witness xml:id=...>` for witnesses, `<facsimile><surface><graphic/><zone ulx=... uly=... lrx=... lry=.../></surface></facsimile>`, `<lb facs="#zone"/>` or `<sourceDoc>`, `<unclear reason="damage"/>`, `<gap reason="illegible"/>`, `<supplied resp="#reviewer"/>` for editorial hypothesis only, `<choice><orig/><reg/></choice>`, `<app><rdg wit="#wA"/><rdg wit="#wB"/></app>`; omit `<lem>` unless editorial base justified. Keep annotations with source ID, `resp` and `cert` only observed/reviewed states. Validate against pinned locally generated TEI schema (ODD profile to document), preserve exact Unicode and coordinate conversions attachment. No raw full TEI publication unless rights permit. [TEI primary sources](https://tei-c.org/Vault/P5/current/doc/tei-p5-doc/en/html/PH.html), [Critical Apparatus](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/TC.html).

IIIF `Manifest` → `Canvas` native folio sequence; Annotation target `<canvas-id>#xywh=x,y,w,h` only after exact mapping from acquired pixels to canvas scale and orientation; fractional/polygon `SvgSelector` only if validated/sanitized. Do not guess canvas coordinates from downloaded JPEG dimensions. Add local line annotations as distinct annotation page, not overwrite remote manifests. If no authorized IIIF service, private local tiled viewer with explicit coordinates; no public proxy or hotlink assumed. [IIIF Presentation API 3](https://iiif.io/api/presentation/3/), [Image API](https://iiif.io/technical-details/).

## Review revision — 31 December 2026
IR01–06 normative amendments supersede draft conflicts: Split physical_object and textual_work; witness references both, typed genre incl chronicle, commentary, paraphrase, translation, printed_canonical_edition, unknown, synthetic. Image_representation capture exact bytes SHA, width/height, source URL/time, rights. Surface physical-object native label/order/side, extent; a combined image may contain two surfaces. Region within extent; acquired pixel integers, half-open codepoint ranges, decimal strings or fixed-point ints for fractions; no duplicate JSON keys. Preserve original codepoints. Actual model layers machine_candidate, diplomatic_candidate (human proposed, not approved), human_diplomatic only genuine qualified independent human and deferred, normalized_comparison derived, emendation/translation separate later. Synthetic review simulated and strictly synthetic, never actual human reading. Review digest binds exact reading version, source/region and rights/policy; same actor or stale raises; changed rights block export. Digested not authenticated signature. Public export is disabled; local allowlisted synthetic metadata/text only, no paths or image bytes. Real source rights and metadata captured artifacts SHA mandatory. Illustrative null sample intentionally invalid.
