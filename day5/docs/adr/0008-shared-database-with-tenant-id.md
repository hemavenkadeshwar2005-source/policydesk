# ADR 8: Shared database with tenant isolation, not one database per customer
Status: accepted

## Context
PolicyDesk serves multiple organisations (such as Acme and Globex) with a small team and low initial customer count. A separate database per customer gives physical isolation and simple per-tenant backup or deletion, while a shared database keeps one schema, one connection pool, and one migration step.

## Options
One database per customer; shared database with `tenant_id` filtering in every query (and PostgreSQL Row Level Security when scaling); separate app instances per customer.

## Decision
Use one shared database with `tenant_id` on every business table, enforced in repository queries (`app/repo.py`) and backed by automated cross-tenant leak tests, with PostgreSQL Row Level Security (`db/postgres/schema_rls.sql`) as a second lock at scale.

## Consequences
One database to migrate, back up, and monitor, with no connection-pool explosion or per-tenant routing logic. The strongest risk of sharing—a missing `WHERE tenant_id = ?` leaking another organisation's data—is mitigated by centralising all SQL in `app/repo.py`, keying caches by `tenant_id`, and gating releases on `0` access leaks; customer data deletion (`DELETE /api/me/data`) and retention still require explicit `tenant_id` filters rather than dropping a file.

## Revisit when
An enterprise contract requires physical data separation, customer-managed encryption keys, or pinning one tenant's data to a specific geographic region.
