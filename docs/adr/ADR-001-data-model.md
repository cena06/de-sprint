## Context
Users: ~6-7 analysts (assumed; read core tables, write to a predictions schema)
and ~15-20 stakeholders (assumed; read-only dashboards).

Requirements: dashboard interactions p95 under 2 s (target 1 s); ~117M rows
after 3 years (assumed); data for trips up to yesterday, ready by 7:00 am.

Workload: read-heavy. One batch of trips loaded per day, writes only to the
predictions schema. Queries are aggregations over millions of rows.

Problems with the raw table today:
1. Zones and payment types are bare codes with no descriptions, so analysts
   must look each one up by hand.
2. Impossible dates (2002, 2009) sit in a January 2024 file and distort totals
   unless every query filters them out.
3. Zone groupings (borough) can change over time. Overwriting them would shift
   old totals and distort trends and model training, so history must be kept.

Constraints: team of 5-6 (assumed) skilled in SQL and BI; 30-day deadline
for a base version; $2,000 for infrastructure and tools (assumed); Postgres in
Docker, a separate analytics database loaded from the customer-facing one,
which must not be slowed down.
