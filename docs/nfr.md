NFR SHEET: Taxi Trip Analytics Platform
Author: Shorya        Date: Dec 25, 2026

Consumers / users:
  - ~6-7 analysts (assumed): read core tables, write to a separate predictions
    schema. Build the dashboard and a demand-forecast layer per zone.
  - ~15-20 stakeholders (assumed): read-only. Use dashboards for decisions on
    car size by passenger count, and discounts in high-volume areas.
  - To confirm with the client: real user counts, and whether green and
    for-hire vehicle data are in scope.

Data volume now / 1 yr / 3 yr:
  - Now: 2,964,624 rows/month, ____ MB in Postgres (to fill in after the reload)
  - 1 yr: about 37.4M rows (assumed +5% growth)
  - 3 yr: about 117.4M rows (assumed +10% average uplift)
  - ELT keeps raw and processed copies, so storage is roughly double.
  - Validate growth assumptions against older months.

Freshness:
  - Dashboards: data complete up to midnight, ready by 7:00 am daily, one
    hour before the analysts' shift. Decisions are planned, not instant.
  - Prediction layer: same daily refresh.
  - Not needed: real-time. Revisit if predictions drive live dispatch.

Query latency target (p95):
  - Dashboard interactions: p95 under 2 s (assumed), no screen sits loading.
  - Dashboard refresh: up to 300 s (assumed) after data lands at 7:00 am.
  - Prediction model runs: separate target, set after timing on large synthetic data.

Availability target:
  - 99% (assumed), about 7.3 h/month. Analytics supports planned decisions
    and higher availability costs disproportionately more.
  - Outages in the morning window matter more than off-hours ones.

RPO (max data loss):
  - Core tables: effectively zero, rebuildable from source via backfill.
  - Predictions schema: 1 day. Nightly backup, stored separately.

RTO (max downtime to recover):
  - Database or dashboard down: 1.5 h (assumed), about 20% of the monthly budget.
  - Nightly load fails: dashboards show last good data with a visible
    last-updated time. Alert if the load is not done by 7:00 am.

Durability / retention:
  - Raw data: 3 years (assumed). ELT, so raw is the source of truth.
  - Processed tables: 3 years (assumed), enough history to train predictions.
  - Predictions: 30 days. Optionally keep monthly accuracy summaries longer.
  - Backups of the predictions schema: nightly, 30 days, stored separately.

Consistency needs (per flow):
  - Dashboard figures: eventual vs source (up to 1 day behind). Each load is
    published all at once (staging table, swap in one transaction).
  - Predictions: eventual. Readers see the previous set until the new set is complete.
  - Row-count reconciliation: exact, run after the load completes.

Security / compliance:
  - Public NYC data has no personal information. For a real client: assume
    anonymised, to confirm. Location data needs privacy review (PIPEDA or
    provincial law).
  - Access: group roles. Analysts read core plus write predictions schema.
    Stakeholders read-only. Log access for audit.
  - Secrets: environment variables from a gitignored .env file locally, a
    secrets manager in the cloud. Rotate if leaked.

Cost ceiling:
  - $250/month (assumed) in the cloud. $0 for the local Docker build.
  - Biggest driver: always-on database. First cut: model-run frequency.

Operability (who is on call?):
  - Alert if the nightly load is not complete by 7:00 am: to the pipeline owner,
    copying the manager. Separate notice to stakeholders plus a dashboard banner.
  - No overnight paging. Escalate if data is more than 2 days old (assumed).
  - Runbook in the repo: docs/runbook.md.

Constraints:
  - Team: 5-6 people (assumed)
  - Existing tech: the core customer-facing database is the source. Read-only,
    extract in the quiet nightly window or from a read replica, never slow it.
  - Deadline: 30 days (assumed). Phase 1: pipeline and dashboard. Phase 2: predictions.
  - Budget: $2,000 (assumed) for infrastructure and tools, excluding salaries.
    About 8 months of running costs at $250/month.
