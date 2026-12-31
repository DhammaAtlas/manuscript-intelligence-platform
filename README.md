# Manuscript Intelligence Platform — local research prototype v0.1

Independent DhammaAtlas research initiative: preserve original manuscript evidence, record uncertainty, and compare readings without claiming machine-generated text is scholarly truth. **This is local code and synthetic workflow, not a published critical edition, trained Sinhala HTR engine or complete research UI.**

## Run (Python 3.12, local)

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B -m unittest discover -s tests -v
DATA_ROOT=$(mktemp -d)  # dedicated private workspace outside checkout
python -B -m mip --root "$DATA_ROOT" demo
python -B -m mip --root "$DATA_ROOT" verify
# optional actual local Tesseract run on a synthetic Roman control ONLY
OCR_ROOT=$(mktemp -d)
python -B -m mip --root "$OCR_ROOT" demo --actual-ocr
```

Open the private workspace `dashboard.html` locally, not via a published site. The dashboard references the private CAS original by file URI; no copied source images are in the repository or exported. The demo creates two synthetic witness images, original candidate and simulated correction versions, simulated distinct reviewer events, a 1:N candidate comparison and a local explicitly synthetic export. It does not certify a manuscript. CLI also supports `correct`, `review-synthetic`, `align-synthetic`, `export-synthetic`, `ocr` and `dashboard`. Review-local identity is simulated, not authentication; actual qualified independent human adjudication is a future gate.

## Real licensed source custody (optional, local only)

`config/source-manifest.json` is a quote-free record of the bounded provider evidence and three exact retrieved representations, not raw images. The optional command below accepts **already acquired and authorized local files**, not download requests. The operator must verify applicable rights separately; never publish captures, private evidence or original bytes. It checks all twelve exact response SHA/length pins, registers chronicle and paraphrase witnesses as separate types, holds combined surface mappings and attempts requested Sinhala-script `sin` baseline only. The provider's web JPEG is not an archival master and folio-group numbering is not passage equivalence.

```sh
python -B -m mip --root "$PRIVATE_DATA_ROOT" import-pins --manifest config/source-manifest.json --pins "$AUTHORIZED_LOCAL_PIN_DIRECTORY"
```

If `sin.traineddata` is not installed, `requested_language_model_unavailable` is logged; no English fallback. Historical OCR remains held even if a model is installed until its exact model licence and pin are independently authorized. No model download or paid inference. No real text certification, crosswalk, variant or export. Existing public DhammaAtlas components are read-only design references; no write integration or schedules changed.

## Documents and verification
20 required design/research docs in `docs/`, including source register, architecture, evidence/language/variant contracts, testing, costs, decisions and distinct AI design challenge (not external peer review). See `docs/19-progress-and-verification-log.md` for actually executed tests/metrics and known gaps. CI is synthetic-only, no source or model download. Pillow version pinned; local Tesseract is optional. The code archive does not contain source bytes, database, local dashboard, review export, credentials or model files. Public/remote publishing remains a separate owner choice. TEI/IIIF validation, full EN/SI interactive review, verified real human adjudication and actual OCR accuracy evaluation are future milestones.
