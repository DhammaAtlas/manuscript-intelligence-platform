# Manuscript Intelligence Platform — project charter

**Draft v0.1 · 31 December 2026 · architecture proposal, not implemented or independently endorsed.** This is standalone DhammaAtlas research, not an MSc assignment. It enables a scholar to trace a transcription, alignment or variant back to a physical witness and exact licensed image region. It does not create an authoritative critical edition by itself.

## Scope and success
- Preserve historical Pāli in Sinhala/Roman and other supported scripts, Sinhala and historical orthographies, palm-leaf and print; never conflate script with language or manuscript with modern edition.
- Discover, record rights, acquire only licensed materials, preserve bytes, segment, generate uncertain OCR/HTR candidates, human review, align verified readings, distinguish spelling from substantive variants and interpretations, export approved evidence with receipts.
- Support reproducible independent scrutiny and accessibility; no paid inference or production dependency on remote models.
- MVP is one legally accessible collection, selected folios, baseline metrics, human correction, one real supported alignment and variant (or explicit absence), minimal dashboard/export; synthetic fixtures are separate and labelled. See 03 and 08/09/13 for actual source and evaluation constraints. No arbitrary accuracy target before independent reference baseline.

## Isolation and ownership
The user authorized discovery, architecture, review, new repository and reversible implementation in order. Proposed repository `DhammaAtlas/manuscript-intelligence-platform`. At the checked moment, exact authorized GitHub lookup returned 404, organization-scoped search returned no manuscript/OCR equivalent, and visible repository names/nearby components were reviewed. This is not proof about repositories outside account access; repeat exact lookup immediately before creation. No writes to existing code, datasets, schedules, hosting, credentials, or shared project state. Licensed manuscript research data are local by default. Publishing disputed interpretations, private data, paid resources, restricted materials or irreversible changes requires explicit owner agreement; do not publish automatically. Public code licence and dataset licences are independent decisions.

## Roles and delivery gates
Project owner controls scope/permissions; evidence custodian records rights and pins files; contributor creates candidates; independent human reviewer adjudicates readings; second reviewer/disagreement adjudicator handles contested material; release verifier independently checks all bytes, receipts and rights; maintainer prepares scoped PRs. Machine roles cannot approve conclusions or function as a fake human quorum. A review of architecture by separate AI agents is an internal adversarial review, not external peer review.

Gate order: discover sources → approved architecture + critique → isolated repo → vertical slice → comparison → UI → export → tested, legally approved release. At a gate failure, preserve prior working material, show evidence/limitations clearly, hold unverified output and continue unaffected research. Deliver reproducible tests, source registry, capacity and performance assumptions, decisions and release log with exact baseline and scope.

## Review revision — 31 December 2026
Distinct AI adversarial review IR01–12: conditional GO for isolated code/synthetic demo only; no external peer review. Real candidate processing only after exact action rights and source identity; genuine adjudication and publication held.
