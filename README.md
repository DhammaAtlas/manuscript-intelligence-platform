# Manuscript Intelligence Platform — local research prototype v0.1

Independent [**DhammaAtlas**](https://dhamma.lankaatlas.org/) & [**LankaAtlas.org**](https://lankaatlas.org/) research initiative: preserve original manuscript evidence, record uncertainty, and compare readings without claiming machine-generated text is scholarly truth. **This is local code and synthetic workflow, not a published critical edition, trained Sinhala HTR engine or complete research UI.**

- **Planned Subdomain:** `manuscripts.lankaatlas.org` *(in development — track progress in this repository)*
- **LankaAtlas Main Portal:** https://lankaatlas.org/
- **DhammaAtlas Portal & Quote Verifier:** https://dhamma.lankaatlas.org/ ([`/verify/`](https://dhamma.lankaatlas.org/verify/))
- **Public Read-Only MCP Endpoint (No API Key):** https://mcp.lankaatlas.org/api/mcp

## Run (Python 3.12, local)

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -m unittest discover -s tests -v
DATA_ROOT=$(mktemp -d)  # dedicated private workspace outside checkout
python -B -m mip --root "$DATA_ROOT" demo
python -B -m mip --root "$DATA_ROOT" verify
# Generic ledger OCR requests now remain held; see the pinned benchmark below.
```

Open the private workspace `dashboard.html` locally, not via a published site. The dashboard references the private CAS original by file URI; no copied source images are in the repository or exported. The demo creates two synthetic witness images, original candidate and simulated correction versions, simulated distinct reviewer events, a 1:N candidate comparison and a local explicitly synthetic export. It does not certify a manuscript. CLI also supports `correct`, `review-synthetic`, `align-synthetic`, `export-synthetic`, `ocr` and `dashboard`. Review-local identity is simulated, not authentication; actual qualified independent human adjudication is a future gate.

## Real licensed source custody (optional, local only)

`config/source-manifest.json` is a quote-free record of the bounded provider evidence and three exact retrieved representations, not raw images. The optional command below accepts **already acquired and authorized local files**, not download requests. The operator must verify applicable rights separately; never publish captures, private evidence or original bytes. It checks all twelve exact response SHA/length pins, registers chronicle and paraphrase witnesses as separate types, holds combined surface mappings and attempts requested Sinhala-script `sin` baseline only. The provider's web JPEG is not an archival master and folio-group numbering is not passage equivalence.

```sh
python -B -m mip --root "$PRIVATE_DATA_ROOT" import-pins --manifest config/source-manifest.json --pins "$AUTHORIZED_LOCAL_PIN_DIRECTORY"
```

Historical ledger OCR remains held even with an installed model; no English fallback, real text certification, crosswalk, variant or export. Generic ledger OCR deliberately does not execute unpinned models. Earlier Roman synthetic observations are retained as engineering measurements, not model authorization. Existing public DhammaAtlas components are read-only design references; no write integration or schedules changed.

## Optional pinned Sinhala synthetic CPU benchmark

Use locally acquired exact README.md, LICENSE and sin.traineddata files under both model directories (tessdata_best and tessdata_fast). Official URLs, exact immutable commit, hashes, sizes and Apache-2.0 receipts appear in config/ocr-model-receipts.json and [the feasibility report](docs/21-sinhala-ocr-baseline.md). No automatic download. The runner checks exact model and licence bytes before starting any engine process, verifies font and TSV config pins, and copies checked bytes to an isolated temporary directory. It accepts no manuscript imagery or source-text input and exports metrics/digests only.

```sh
python -B -m mip.ocr_benchmark \
  --root "$PRIVATE_BENCHMARK_ROOT" \
  --model-root "$MODEL_ROOT" \
  --font-root "$SINHALA_FONT_DIRECTORY" \
  --tsv-config "$LOCAL_TESSERACT_TSV_CONFIG"
```

The prior 64-recognition synthetic print CPU baseline measured held CER 2.26%, WER15.38%; both models matched outputs on that tiny artificial corpus. Twelve separately conducted historical smoke trials remain unscored (four empty outputs). No genuine historical accuracy claim. Repository CI is unchanged, offline and synthetic-only (no model downloads or actual inference). Missing/wrong pins, invalid instrumentation and historical scope are tested as fail-closed cases. The generic ledger cannot promote historical OCR.

## Documents and verification

20 required design/research docs in `docs/`, including source register, architecture, evidence/language/variant contracts, testing, costs, decisions and distinct AI design challenge (not external peer review). See `docs/19-progress-and-verification-log.md` for actually executed tests/metrics and known gaps. CI is synthetic-only, no source or model download. Pillow version pinned; local Tesseract is optional. The code archive does not contain source bytes, database, local dashboard, review export, credentials or model files. Public/remote publishing remains a separate owner choice. TEI/IIIF validation, full EN/SI interactive review, verified real human adjudication and actual OCR accuracy evaluation are future milestones.

## Machine-Readable & AI Access

- **Ecosystem Discovery:** [`https://lankaatlas.org/llms.txt`](https://lankaatlas.org/llms.txt) · [`https://lankaatlas.org/llms-full.txt`](https://lankaatlas.org/llms-full.txt) · [`https://lankaatlas.org/ecosystem.json`](https://lankaatlas.org/ecosystem.json) · [`https://lankaatlas.org/sitemap.xml`](https://lankaatlas.org/sitemap.xml)
- **DhammaAtlas Discovery:** [`https://dhamma.lankaatlas.org/llms.txt`](https://dhamma.lankaatlas.org/llms.txt) · [`https://dhamma.lankaatlas.org/sitemap.xml`](https://dhamma.lankaatlas.org/sitemap.xml)
- **Public Read-Only MCP Endpoint:** `https://mcp.lankaatlas.org/api/mcp` ([Health](https://mcp.lankaatlas.org/healthz))
