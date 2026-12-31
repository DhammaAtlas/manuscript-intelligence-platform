# UI/UX design — scholarly reading desk

**Wireframes and design proposal; not a working or tested UI.** The primary task is inspecting manuscript evidence, not graph spectacle. Use a calm neutral reading desk with a restrained warm parchment/ink option, stable spatial context, large source zoom and explicit state. Default EN or saved `si`, with source-script Pāli always preserved; chrome translates EN/SI completely. Source labels do not imply translation; optional transliteration is a separate toggle. Typography candidates: locally bundled, licence-checked Noto Sans Sinhala and readable Latin serif, generous line height; proper Sinhala combining marks and keyboard input must pass testing. Never put uncertainty in colour alone.

## Navigation and wireframes

```text
COLLECTIONS | Manuscript  ▾ | Folio 2r ▾ | Search | EN / සිං | Review status
┌───────────────────────────┬──────────────────────────────────────┐
│ Facsimile [− + Fit]      │ WITNESS A · 1863? catalogue dating   │
│ Source/rights badge       │ Diplomatic (reviewed / held)          │
│                           │ ┌ l.1 original reading ── uncertainty│
│ high-resolution image     │ ├ l.2 editable candidate  [revert]    │
│ with selectable line box  │ └ l.3 ...                            │
│                           │ Layer tabs: candidate | diplomatic  │
│ Mini map  [region id]     │ | comparison-normalized | translation│
│ Original / derivative     │ Receipt → image coords, digest, rights│
└───────────────────────────┴──────────────────────────────────────┘
Compare witnesses | Review queue | Export (approved only)
```

- Explorer: catalogue search, date ranges with uncertainty, physical form, language/script independent filters, manuscript identity and licence status (view/download/export). Record date range attribution, not computed age. Empty states: no results vs unprocessed vs access denied. Do not show blank workbench by default; overview cards and one authorized fixture/sample selection.
- Viewer: deep zoom and pan, click line to highlight synchronized transcription, keyboard focusable region list for non-pointer interaction, fit/reset/fullscreen, original/derived side by side; source master dimensions and exact crop coords accessible. Mobile stacks image above reading with sticky compact toolbar and a region navigation list; no forced side-by-side clipping. If image access denied/unavailable show citation and explicit reason, not placeholder presented as actual image.
- Transcription: immutable predecessor, editable candidate, undo as new version, uncertainty buttons (`unclear/gap/illegible/damaged`, alternate reading), notes and optional reversible transliteration. Compare original codepoint sequence with normalized suggestion; no auto-correct by language model or invisible spelling replacement. Candidate confidence label shows engine/method, not verified probability. Visible human review state and evidence hash on every line. Save only candidate, distinct approve/reject action; conflict check on stale versions.

```text
COMPARE: Verified passage alignment · reviewed / candidate · no contradiction inference
Left witness [folio / reading v]     Right witness [folio / reading v]
| original image crop |              | original image crop |
| diplomatic line(s)  |   ⇆ range    | diplomatic line(s)  |
| normalized overlay  |   1:N /?     | normalized overlay  |
Variant list: spelling | substantive | gap/damage | uncertain | editor note
Open evidence dossier → exact citations, reviewed alignment, revisions, rights
```

- Parallel text: synchronized passage navigation, unlock scrolling for differing line counts; side-by-side at wide widths, tabs or stacked narrow view with exact same ID/position. Hyperlinks to native source where permitted, never fictional deep links. Raw/diplomatic defaults; diff highlight toggles normalized overlay. Orthographic/substantive/editorial/translation distinction; uncertain alignment held, no invented split or contradiction.
- Variant explorer: filters evidence category, variant type, certainty, review state, date/witness scope; alternate candidates visible with source coordinates. Evidence dossier shows acquisition, hash, source URL, language/script, derivative transform history, review versions, editorial notes and copy citation. Copy includes exact witness/folio/region/version + retrieval date if allowed; no hidden unverified text.
- Review queue: status, image quality, uncertainty/damage, assignments, required second review and reviewer conflict; independent reviewer does not inherit contributor's verdict. Default priority based on unresolved reference utility and verified rights, not AI confidence alone. Search is read-only and explicit scope. Dashboard counts rights-checked sources, pages processed vs staged, reviewed/held/unresolved, exact numerator/denominator metrics for CER/WER and evaluation split, time/page and failures; synthetic metrics separate. No fabricated benchmark widgets.

## Interaction, accessibility and performance acceptance
Use an explicit image loader (tiles where permitted; limited local derivatives) and lazy page data; don't load all manuscripts or compare across all images on search. Accessible text equivalents for regions, differences and status, focus indication, reduced motion, contrast WCAG AA, keyboard-only viewer controls, Unicode input and font-size preference. Test 1440px, 1280px and 390px, 200% zoom, screen reader landmark and form semantics, Sinhala/EN chrome, Pāli script and source ordering. Use original images as evidence only; colourized/AI restoral, if studied later, labelled derivative and never defaults. No 3D to avoid cognitive load and GPU demands. Candidate design must be independently reviewed (18) and tested; exact contrast/layout/latency not yet measured.

## Review revision — 31 December 2026
IR10: later measure 390/1280/1440 width, 200% zoom, WCAG contrast 4.5:1 ordinary/3:1 large/nontext, focus/keyboard/screen reader, live Sinhala, image/crop requests, p50/p95 and heap cold/warm. First vertical slice minimal local HTML image and candidate view only, not full interactive EN/SI editor or browser verification.
