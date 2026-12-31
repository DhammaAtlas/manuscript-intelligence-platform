# Agent architecture

**Proposed design.** Agents are bounded workers with typed inputs/outputs and evidence receipts, not autonomous publication. Deterministic algorithms first; optional local ML must outperform or demonstrably complement baseline and remain candidate-only. No paid inference dependency.

| Logical role | Deterministic responsibility / potential model | Output + hold condition |
|---|---|---|
| Discovery | Query allowed catalogue endpoints and normalize identity | Candidate source and catalogue URL; no assumed rights |
| Provenance | SHA-256 byte validation, source identity, permissions per action and acquisition date | Asset+licence decision; unknown rights or mismatch held |
| Image | Open-image validation, mask/region geometry, bounded crop; learned layout candidate | Derivative with exact parameters, confidence; damaged or unbounded geometry held |
| Transcription | CPU OCR adapter; optional local HTR candidate with pinned model | Region-spanning OCR attempt, raw output, model score semantics; no auto-accept |
| Alignment | Anchors+monotonic range DP, optional retrieval rerank | Ordered range pair, score, alternate candidates; no forced tie/translation equivalence |
| Variant | Deterministic grapheme diff, reviewed normalization rules; possible classifier suggestions | Typed variant candidate, alternate classification, lineage; source absence/unclear held |
| Verification | Independent replay of provenance, role, schema, bounds, review and rights | Pass/hold and per-gate reason; no scholarly conclusion by hash alone |
| Reporting | Template from reviewed records only; optional local draft interpretation | Observation/hypothesis/interpretation separated; unapproved source omitted |
| QA | Separate regression fixtures, mutation and role tests, scope/report comparison | Test report including failures and baseline/pin; block release on deterministic gate failure |

## Harness and policy
Coordinator schedules bounded independent tasks with one corpus writer transaction. `JobInput{task_id, stage, allowed_artifact_ids, config_hash, expected_input_hashes, limits}` → `JobResult{task_id, attempt, state, output_artifact_ids, receipt_ids, timings, errors}`. Logs are metadata-only; no full source, prompts containing raw text or credentials. Model prompt/output local only, policy applied before sending (no network by default). Tool adapters expose typed allowlist capabilities; recorded acquisition is separate from ordinary CPU processing. An agent cannot authorize rights, elevate a human role, modify evidence, publish or write other repositories. A model never acts as reviewer, even if a separate agent is asked to check it. Report conflicting evidence and scope limits. Human reviewers can reject/correct or abstain; contested cases need independent second human adjudication. No automatic escalation to paid service.

```mermaid
sequenceDiagram
 participant W as Coordinator
 participant M as Candidate worker
 participant Q as Deterministic verifier
 participant R as Human reviewer
 participant E as Export gate
 W->>M: Exact input hashes + scoped capability
 M-->>W: Candidate + versions + uncertainty
 W->>Q: Replay byte/provenance constraints
 Q-->>W: Pass or held
 W->>R: Source region + candidate + alternatives
 R-->>W: Separate signed/attributed review event or abstention
 W->>E: Approved immutable version + rights decision
 E-->>W: Quarantined or approved export manifest
```

Measure each learned component against a deterministic baseline with identical held-out references, CPU/GPU time, error and correction workload. If a model is not demonstrably useful, retain the simpler deterministic component. Reporter must distinguish candidate confidence, independently adjudicated reading and publication status.
