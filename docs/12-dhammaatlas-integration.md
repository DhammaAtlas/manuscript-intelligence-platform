# DhammaAtlas integration — read-only, versioned and optional

**Read-only discovery, 31 December 2026.** The organization-scoped repository search surfaced 12 visible entries, including nonpublic projects; details of nonpublic sources are deliberately excluded. Exact proposed repository lookup returned 404 and manuscript/OCR repository search no result. Discovery is not proof no hidden project exists; repeat exact lookup immediately before any creation. No upstream changes made. Public repository evidence below is tied to observed default-branch documents, not a promise of current release counts.

| Public component | Actual evidence inspected | Reuse / boundary |
|---|---|---|
| [Tipiṭaka knowledge graph](https://github.com/DhammaAtlas/tipitaka-knowledge-graph/blob/main/docs/ADDING_A_COLLECTION.md) | doc blob `7ee195a1a527ecb7bbe3f7d8cad1a041b0205c2c`, architecture snapshot blob `cf044be3c978bc9fe36816d1d47c713918ddd8ed` | Use receipt IDs/native anchors and manifest/source pins. Exact bilingual source kept local; structural/lexical mention != semantic edge; editorial scope/conditions separate. Do not modify or republish source quotes. |
| [Jātaka knowledge graph](https://github.com/DhammaAtlas/jataka-knowledge-graph/blob/main/docs/OCR_PREPARATION_BENCHMARK.md) | existing 1928 print QA benchmark and [source-complete pilot](https://github.com/DhammaAtlas/jataka-knowledge-graph/blob/main/docs/PUSKOLA_GOLD_STANDARD.md) | Borrow design for physical row anchors, hashed facsimiles, excluded uncertain rows, source-category labels and negative transformation tests. No claim that historical Sinhala print performance transfers to palm leaf; no data copy without rights. |
| [Tipiṭaka release assets](https://github.com/DhammaAtlas/tipitaka-release-assets) | `asset-manifest.json` observed blob `f578b4ff0f19d754724ac2f5f9eefaaec3ba9565`, `data/`, `assets/`, `licenses/` | Immutable release manifest pattern; quote-free metadata; independently verify exact version and rights before use. Git blob hash is not SHA-256 contents hash. |
| [Dhamma ontology](https://github.com/DhammaAtlas/dhamma-ontology) | README blob `1d9a698cfd76e2535ae133dcc1912e86c2e26b06`, describes v153 pin with 214 canonical and 82 contextual headwords | Read-only stable ASCII concept IDs and multilingual labels. Independent pinned package, not current graph count. No new ontology concepts/semantic claims by this project. |
| [Dhamma research MCP](https://github.com/DhammaAtlas/dhamma-research-mcp) | README blob `009ef8ddf39b11dd7a8afd847d658edc7091c46f`, v0.3, 11 bounded tools and pinned older snapshot | Optional read-only lookup and citation formatting; check scope and exact source coverage (not enough for every manuscript receipt). No write tools, tokens or credentials shared. |
| [Dhamma research agents](https://github.com/DhammaAtlas/dhamma-research-agents/blob/main/docs/MVP_STATUS.md) | architecture docs `e778d6093ebb8c5b7ba77597e4f186bf747a129a`, MVP `de1c745846d1bd20e4d41502d59c7fb0ef9521ac`, provenance local claim/review/export gates | Reuse evidence-first role contracts, no duplicate claim workbench; distinct manuscript image ingestion, transcription and variant apparatus. Optional export adapters only later. |
| [DhammaAtlas portal](https://github.com/DhammaAtlas/dhamma-atlas) | README blob `4e1e688d27ee1555c7501ea6c230f70c263afeb6`, static landing and lazy unified index | Potential eventual link to approved explorer; no portal edits or automatic registration now. |

Generic additional lesson: separate nonpublic archive data from metadata; local rights-aware custody and independent release approval. Nonpublic details remain excluded from docs and exports. Existing graph integrations never hold manuscript approval keys and do not certify a transcription merely by lookup hit.

## Export contract (versioned, explicit consent)
New project writes `export/<release_id>/manifest.json` plus `readings.ndjson`, `alignments.ndjson`, `variants.ndjson`, `review_summary.json` and optional rights-cleared TEI XML and IIIF annotations. Root manifest contains schema release, content digests and bytes of each file, exact project/source/model revisions, publication permission scope, limitations, reference registry, source category and previous/superseded release IDs. Default public-safe metadata projection is **quote-free**, no private IDs or images. A rights-cleared full export is separate profile, never fallback if metadata projection fails.

Example metadata shape (illustration, invalid until real digests and review exist):

```json
{
  "schema_version":"0.1.0",
  "release_id":"synthetic-demo",
  "profile":"synthetic_test_only",
  "source_category":"canonical_witness",
  "manuscript_reading_id":"demo-reading-v2",
  "alignment_id":"demo-alignment-v1",
  "canonical_ref":{"namespace":"tipitaka-bjt","ref":null,"snapshot_sha256":null},
  "review_status":"held",
  "receipts":[],
  "licence_scope":"not_a_public_release",
  "coverage_note":"No demonstrated alignment"
}
```

Real consumer acceptance requires exact canonical reference namespace, edition+snapshot manifest digest and validated source path; canonical ref is nullable until actual passage match demonstrated. Keep BJT Pāli, BJT Sinhala translations, commentary, historical witnesses and modern expositions separate. Native BJT anchor and CST/SuttaCentral IDs not interchangeable; explicit crosswalk evidence, not invented mapping. Resolve missing canonical IDs to `not_indexed_in_snapshot` or `unresolved`, never fabricate. Textual correspondence, lexical observation and substantive variant are typed, not automatic new graph `causes`/identity relation. Existing consumers ingest only after independent schema/privacy/rights/content review and explicit release authorization. No automatic upstream merge or schedule updates; all writes confined to this new isolated project. Optional public `dhamma:manuscript/` namespace proposal requires coordination in future, not promised.
