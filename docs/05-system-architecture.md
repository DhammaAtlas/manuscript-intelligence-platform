# System architecture

**Provisional recommendation; no implementation claimed.** Select the stack after source and OCR research. The accessible OPenn and Wellcome candidate formats support immutable image bytes, local annotations and portable exports. The existing print OCR benchmark is not evidence of palm-leaf accuracy.

## Compare practical stacks

| Attribute | A. Local Python modular monolith | B. .NET API + Python OCR process + Next.js/Postgres | C. eScriptorium/Kraken annotation service + independent export |
|---|---|---|---|
| Core | Python CLI, SQLite local, content-addressed files; FastAPI loopback and Vite/React TS later | ASP.NET Core service, PostgreSQL, Python worker IPC, Next.js UI, object store | Existing HTR/annotation workflows; Python evidence adapter, export and review ledger |
| Research velocity | One Python evaluation stack; simple reproducible CLI and synthetic CI | Strong C# maintainability for multiuser enterprise; integration and deployment complexity higher | Faster candidate annotation if rights/model fit; evaluate data/local language UX and exact provenance compatibility |
| CPU/local | Native Tesseract process, optional Kraken model in isolated profile; no mandatory GPU | Also feasible but multiple runtime/service dependencies | Local container stack and HTR profile may need more RAM/maintenance |
| Durability | SQLite transactions + content-addressed original; one writer, backups | Postgres concurrency and multiple reviewers, extra service | Existing platform export semantics, separate source custody required |
| Interop | IIIF 3 / TEI P5 + JSON contracts; static read-only public output | Same contracts via richer API | PAGE/ALTO/text exports; verify TEI/IIIF conversion and author permission |
| Cost/risks | No external service for MVP; single-writer ceiling and local storage | More compute, operations and attack surface; unnecessary for small corpus | Deployment/rights risks; not substitute for independent acceptance or source-level lineage |

**Recommend A**. Reuse HTR tool output, not a second production review system. Reconsider B if multiuser latency or durability requires a shared database; C may be an optional interoperable annotation adapter after evaluation. Evidence schemas and CLI are independent of UI. Read [SQLite WAL](https://www.sqlite.org/wal.html): one local writer at a time, not a network filesystem database. PostgreSQL later via migration/export—not dual writing now. Use Docker optional pinned base image, native virtualenv for development, CPU test on clean runner; model downloads separately pinned and consented.

## Components & data flow

```mermaid
flowchart TD
 D[Discovery metadata] --> R[Rights/action register]
 R -->|allowed| A[Acquisition: immutable bytes + hash]
 R -->|unknown/denied| Q[Hold queue]
 A --> P[Quality + preprocessing derivatives]
 P --> L[Script/layout regions]
 L --> O[OCR/HTR candidates]
 O --> C[Diplomatic correction review]
 C -->|human approval| N[Normalization overlay]
 N --> B[Alignment + variant candidates]
 B --> H[Human review/adjudication]
 H --> G[Independent evidence gates]
 G -->|approved rights + lineage| E[Versioned digested export]
 G -->|failure| Q
 E --> S[Approved-only search / API]
 E --> I[Optional DhammaAtlas consumer review]
```

Suggested modules: `source_register` (metadata/rights); `objects` (blob store, integrity, transforms); `layout` (regions and coverage); `recognize` (engine adapter only); `readings` (versioned layers); `align` (candidate ranges); `variants` (taxonomy/diff); `review` (append-only decisions); `verify` (deterministic release checks); `export` (data projection/TEI/IIIF); `web` (loopback UI). Python CLI first: `mip register`, `mip import`, `mip process`, `mip review`, `mip align`, `mip verify`, `mip export`. CLI statuses do not hide unprocessed pages. No external network in default tests. Explicit optional acquisition command uses registered URLs, rights and limits.

## State, recovery, scalability
- SQLite `foreign_keys=ON`, migrations tracked, `WAL` with local writer and timed checkpoint, consistent backup API rather than copying a running DB. Blobs write temporary siblings, fsync/verify digest and atomic rename; DB reference only after durable blob. Blob ID is `sha256:<digest>`; duplicate bytes deduplicate while provenance records remain separate. Immutable original, derivatives each own digest and transform lineage. Content-addressability is not cryptographic signature, source authenticity, or scholarly correctness.
- Work item key is SHA over exact source hash + stage/version + config hash + optional engine/model hash. Job states `queued/running/succeeded/failed/held` with lease/heartbeat, bounded retries and append-only attempt events. Only matching complete result reused; partial output never exported. No hidden recomputation on UI hover. Per-image artifact limits, staged processing, line/crop lazy loading and paged results. Search FTS only reviewed and permitted text, fallback deterministic normalized search; preserve original script & reconstruction offsets. Vectors/GraphRAG later optional retrieval suggestions with benchmark; never source truth.
- Use typed API contracts and stable opaque IDs; ID does not imply source sequence. Read-only external endpoint is static export first. FastAPI loopback binds 127.0.0.1, reviewer write only behind local session controls; network use later requires authentication and authorization gate. Next.js SSR/3D not required for scholarly image viewer. Optional CPU/GPU adapters share exact input/output contracts and comparable metrics. No multispectral inference from ordinary RGB scans.

For facsimiles/regions use [IIIF Presentation 3](https://iiif.io/api/presentation/3/) and TEI [Critical Apparatus](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/TC.html). See 07 mappings. Full end-to-end architecture review pending (18); docs 08/09/13 must record model evaluation before Phase 4.

## Review revision — 31 December 2026
IR01–06: local image import only, no URL downloader; SQLite CAS one worker, append-only records. Source capture/rights digests and version separate from computational cache. Multiple surface-to-image associations; acquired JPEG/PNG pixels not archival master. Digested local export, not authenticated signature. Synthetic-only export. Bounds: 32 MiB image, 65,536,000 pixels, 4 MiB metadata, 120s OCR, one worker, disk guard, no external retrieval. No public release.
