---
name: flyway-migration
description: Add a Flyway migration to a digit3 service the platform way — a new V<yyyyMMddHHmmss>__<desc>.sql that sorts last, no schema prefix, the service's own history table, an index for every search filter, @Size matching the columns — and keep the Java and OpenAPI in step. Use whenever a change needs a new table, column, index or view, or touches src/services/<svc>/src/main/resources/db/.
argument-hint: <service> <short description>
---

# Add a Flyway migration

Schema changes go through Flyway only. The same files run against `public` (the service's `-db` image,
through `db/migrate.sh`) and, in schema-per-tenant mode, against every tenant's schema (tenant-migration).
The always-on rules are in `.claude/rules/migrations.md`; this is the procedure.

## 1. Look before writing
```bash
svc=src/services/<svc>
ls $svc/src/main/resources/db/migration | tail -5                     # the newest version on this branch
grep -n 'schema-table\|flyway' $svc/src/main/resources/application.properties
git log --oneline -5 -- $svc/src/main/resources/db/migration
```
- An existing migration is immutable once it's on master: fix forward with a new file, even for a typo.
  The guard hook stops the edit.
- Note the history table (`digit.tenant-migration.schema-table`, usually `<svc>_schema`); it must equal
  the `-table` in `db/migrate.sh`. Never introduce a second one.
- Check whether the service keeps boot-time Flyway off (most do). Don't turn it on to make something work.

## 2. Write the file
Name it `V$(date -u +%Y%m%d%H%M%S)__<snake_description>.sql`, so it sorts after every migration on master.
- Plain SQL, one concern per file, a first-line comment saying why.
- No schema prefix on tables, sequences, views or types: the tenant's `search_path` holds only its schema,
  and `public.` would write to the shared schema.
- Follow the table conventions the service already uses (id type, `tenant_id`, audit columns, epoch-millis
  `bigint` timestamps); copy from its newest table rather than inventing new ones.
- An index for every column a search API filters on, led by `tenant_id` where the table has it; unique
  constraints lead with `tenant_id` too.
- Dropping or renaming a column takes two changes: first the code stops using it, then a later migration
  drops it. Say so in the plan's Risks.

## 3. Keep Java and the contract in step
- The entity or row mapper matches the new columns and types.
- Request fields: `@Size(max = n)` equals `varchar(n)`; the OpenAPI schema has the same `maxLength`.
- A new search filter means a repository predicate, the index and a test that uses the filter.

## 4. Prove it
```bash
cd src/services/<svc> && mvn -B -q test                             # compiles, unit tests
docker build -t <svc>-db:local src/main/resources/db                # the -db image packs the new file
```
Then, with the e2e stack up, rebuild and restart the service and run its suite in both tenancy modes
(`karate-feature` skill). A checksum error on an existing version means an applied file was edited:
put it back and add a new file. `scripts/sdlc/check.py` fails if the new file sorts before master's newest
migration, which happens after merging master into a long-lived branch; give it a later timestamp.
