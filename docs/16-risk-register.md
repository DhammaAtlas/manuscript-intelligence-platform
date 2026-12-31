# Risk register

**Draft; severity and mitigations qualitative until measurements.** Owners are proposed roles, not named individuals assigned automatically. Residual risks held or accepted only through defined gate.

| ID | Risk | Impact / likelihood | Mitigation, detection and gate | Role / residual |
|---|---|---|---|---|
| RK01 | Catalogue access mistaken for republication rights | High / high | Asset-action decisions, evidence links, legal hold unknown, independent approval | Custodian; residual source terms ambiguity |
| RK02 | Wrong physical object/folio/CST crosswalk | High / medium | Native shelfmark/order/recto/verso and independent content alignment; exact pins | Provenance; no inferred equivalence |
| RK03 | OCR confidence masks false transcription | High / high | Raw+candidate separation, held damaged spans, independent gold and character/word error + false-confidence slices | Evaluation; no auto-promote |
| RK04 | Unicode normalization/transliteration deletes variant | High / medium | Exact diplomatic bytes, explicit reversible mapping or loss report, normalization only overlay | Linguist; hold unmatched script |
| RK05 | Line/region crop mapping wrong after transform | High / medium | geometry invertibility, orientation/master pixel scope, overlay mutation tests | CV engineer |
| RK06 | Repeated formula leads wrong textual alignment | High / high | 1:N/N:M, context+anchors, alternative scores, human review/multiple matches | Textual scholar; no forced alignment |
| RK07 | Translation differences falsely labelled contradiction | High / medium | category separation, explicit observed variants only, reviewed editorial commentary | Textual scholar |
| RK08 | Human review independence not available | High / high | real human availability required; local self-attested identity not proof, contested adjudication; release code only if no review | Owner/reviewer |
| RK09 | Private/rights-restricted content leaks in public output | High / medium | separate local data, allowlisted projection, synthetic sentinel scans, no egress, no auto-publish | Security; no release absent checks |
| RK10 | Malicious URL/image/XML/LLM prompt exploits system | High / medium | allowed destinations + limits, sandbox parsers, strip scripts, data not instructions, fail closed | Security |
| RK11 | Job interruption/device failure or hash mismatch | Medium / high | CAS atomic writes, leases, idempotence, backup replay, partial status; no stale cache | Operations |
| RK12 | Pipeline overengineered or interferes with running projects | Medium / high | local monolith, exclusive isolated paths, defer microservices, bounded compute; report contention, do not modify schedules | Maintainer |
| RK13 | Misleading benchmark leakage/representativeness | High / high | split by manuscript/scribe/edition, gold held out, uncertainty/genre slices, raw CER+WER and denominator, no source generalization | Evaluation specialist |
| RK14 | Source lost/changed/unreachable | Medium / high | licensed local bytes pin and metadata snapshot, no challenge bypass, changed source new version, no substitution | Custodian |
| RK15 | UI inaccessible to Sinhala readers/mobile reviewers | Medium / medium | native text/keyboard and responsive WCAG AA tests; source text not canvas glyph atlas | UX reviewer |
| RK16 | Overclaim historical truth, dating or independence | High / medium | attributed date ranges, separate interpretations, no verified historical claims from OCR or hash; disclose AI review | Scholar/reporter |
| RK17 | Licence changes after public release | High / medium | explicit asset/action rights, restricted default, tombstone and withdrawal path; publication irreversible downstream | Owner/custodian |
| RK18 | Dependency/model supply-chain risk | High / medium | exact pinned versions,digest, offline synthetic CI, license/SBOM audit | Maintainer/security |

No risk is closed by this draft. Use 18 for findings and resolutions; only measured tests or genuine scholarly adjudication close specific risks.
