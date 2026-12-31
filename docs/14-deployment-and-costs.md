# Deployment and costs

**Scenario estimates, not price quotes or promised hosting.** No paid AI/model API, no required paid database, no purchase. Use existing local/cloud research workspace only when available and isolated; CPU default, optional local GPU. Cloud connection/compute constraints must not silently delay other projects. Costs below use illustrative £0.30/kWh (not the owner's rate) and incremental power draw; hardware already owned, no labour/backup included. Actual OCR speed/energy unknown until measured.

| Scenario | Assumptions | Estimated incremental operation |
|---|---|---|
| Development | existing laptop/desktop, ~50 W, 2 hours/day for 30 days; 10 GB existing disk | 3 kWh/month ≈ £0.90; software inference/API £0; storage £0 if existing space |
| MVP local research | existing machine, 100 folios × assumed 8 MB master (0.8 GB), derivatives up to 2× master (1.6 GB), metadata negligible; 50 W over 20 processing hours | ~2.4 GB + backup, 1 kWh ≈ £0.30 processing; local reviewer UI no public hosting charge |
| Moderate private usage | 20,000 folio images × illustrative 8 MB = 160 GB masters, derivative budget 2×, sum 480 GB before backup. 1 extra complete backup => ~960 GB; size varies by source | existing storage if available, otherwise hardware cost unknown/approval needed. Example 100 CPU hours × 50 W = 5 kWh ≈ £1.50; 100 GPU hours × 200 W = 20 kWh ≈ £6, not model throughput predictions |
| Public MVP metadata | authorized static metadata-only snapshots, existing org hosting if permission, free-tier verified at actual deployment | target £0/month hosting, subject to provider quotas. No image replication, paid API or mandatory custom domain. Confirm policy, rate/storage limits, licence and deployment authorization at release. |

Research metrics separately: wall-clock sec/page, CPU/GPU time, peak RSS, number of lines/crops, power estimate or metered energy, human correction min/page, cost/page = measured power×duration×actual tariff / pages. Publish CPU/GPU hardware/config and dataset size; no per-page estimate passed off as measurement.

## Deployment plan
Native Python virtualenv with pinned dependencies, optional Docker image digest and engine/model checksums, CI runs synthetic offline fixtures with no third-party credentials. Data root separate from Git and build; optional machine-specific authorized cache, explicit acquisition. Local CLI first, then loopback web reviewer; expose no user data or internal file IDs on public web. A single local DB+blob root per workspace. Backups and restore proof before large corpus; scheduler not shared with other projects. Public export only if source rights, coverage, privacy, independent review and integrity checks pass; deploy static approved rights-minimal metadata and verify exact disjoint build bytes. No automatic deployment from candidate branch. Paid storage, domain, GPU cloud, managed DB or hosted write endpoints require explicit approval. Revisit multiuser service when actual contention and measured load justify it.

## Review revision — 31 December 2026
IR11: this document's illustrative £0.30/kWh scenario sole operational estimate; actual processing energy/throughput/review costs unmeasured. One worker, disk guard, no paid infrastructure; pause own jobs on contention and preserve other schedules.
