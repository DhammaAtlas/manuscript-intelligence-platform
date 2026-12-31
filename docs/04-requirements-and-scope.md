# Requirements and scope

**Proposed, not implemented.** IDs below are requirements, not test results. Source rights and independent review override convenience.

| ID | Priority and requirement | Acceptance evidence |
|---|---|---|
| R01 | Must: immutable licensed source identity, repository, object/witness, image and exact SHA-256 | Replay source bytes, image dimensions and declared rights; reject wrong hash, missing action permission |
| R02 | Must: page/folio recto/verso label + pixel geometry/transform history | Overlay crop maps to acquired master; bounds validated; original never overwritten |
| R03 | Must: keep script (`Sinh`, `Latn`, etc.) and language (`pi`, `si`, `und`) independent | Roman Pāli and Sinhala-script Pāli test, mixed/unknown spans held; no forced spelling normalization |
| R04 | Must: diplomatic, normalized, emendation and translation distinct; explicit gaps/unclear text | Round-trip versioned source text, human uncertainty; no destructive update; no AI text labelled approved |
| R05 | Must: offline repeatable OCR/HTR baseline, CPU path | Model+binary pins, image derivative chain, time/cost/CER/WER evaluated against human ground truth; no hosted inference |
| R06 | Must: candidate/reviewed/approved/rejected/superseded history; role segregation | Unauthorized promotion, same actor approving own candidate, stale revision and unresolved dispute denied |
| R07 | Must: range-safe alignments and variant taxonomy | Alternate 1:N, N:1, N:M, transpositions/gaps, uncertain spans; no false 1:1; translation difference not contradiction |
| R08 | Must: bilingual EN/SI UI, Pāli text display in source script and optional transliteration | Keyboard-only, mobile 390px and desktop, accessible alternatives, visible rights/state labels |
| R09 | Must: source/line/reading/review export and citations, TEI/IIIF compatibility | Offline fixture exports pass schemas, dereference all local IDs and round-trip geometry/text; withheld rights exclude content |
| R10 | Must: existing project protections | No upstream writes or schedules touched; read-only pinned snapshot adapters, versioned export accepted only independently |
| R11 | Must: privacy/security including malicious image/XML/URL handling, no raw source in logs or static site | Negative security tests; import quarantine, network allowlist, restricted files not included in artifacts |
| R12 | Must: crash-safe incremental processing, provenance completeness and evaluation dashboard | Resume by exact input and code fingerprint; failed runs remain partial; denominator and review coverage separately reported |
| R13 | Should: accessible locally hosted comparison, image tiling and search | Bounded asset fetch; controlled feature with no required online connection |
| R14 | Later: other scripts, local learned models, multispectral, authorized multiuser review, generic public API | Only after source rights, representative split, benchmark and architecture gates |

## Evidence categories and exclusions
A physical witness (copy), its image surrogate, diplomatic reading, transcription correction, normalized comparison layer, conjectural editorial emendation, translation, canonical printed edition, commentary/subcommentary and later exposition are separate typed objects. Variant is an observed comparison between identified reviewed readings, not doctrinal or historical disagreement. A manuscript's date estimate is source-attributed range, never fabricated from image appearance. A rights declaration is scope-specific, not permission inherited from its catalogue.

MVP excludes automated historical dating/authorship, root-text reconstruction by language model, automatic consensus, generated facsimiles as evidence, hosted administrative write endpoints, large corpus ingest, cross-project write permissions and real-time remote training. No real manuscript samples selected until 03 documents each exact action's authorization. Initial candidate pair is OPenn Mahābodhivaṃsa folio images (Pāli; two distinct physical witnesses); Sinhala candidate is distinct Wellcome paraphrase, not a matched canonical passage. Relevant parallel content must be demonstrated, not presumed.

## Review revision — 31 December 2026
IR01–06: distinguish physical object, textual work/genre, witness, acquired representation, physical surface and region; one image can capture multiple surfaces. Chronicle, paraphrase, translation, printed edition and synthetic distinct. Geometry integer acquired pixel extents; rights per exact asset/action/capture, candidate layer never approved by model; synthetic simulated review only, real qualified human approval deferred.
