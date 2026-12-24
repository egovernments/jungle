---
name: karate-feature
description: Write or extend Karate end-to-end scenarios in digit3's e2e-tests/ for a change's success criteria — including the tenant-isolation scenario every endpoint change needs — following e2e-tests/docs/AUTHORING.md, and run them against the Docker stack. Use when a plan's Proof names an e2e scenario, when adding a Karate feature, builder or setup step, or when asked how to run the e2e suite for a service.
argument-hint: <service> [criterion ids]
---

# Karate scenarios for a change

`e2e-tests/docs/AUTHORING.md` is the guide: layout, the `ctx` seed, `utils` helpers, assertions and twelve
pitfalls already found. Read it first, and model new scenarios on `services/idgen/`. This skill adds what
the SDLC needs on top.

## Where it goes
- `e2e-tests/src/test/resources/services/<dir>/<area>-positive.feature` or `-negative.feature`, tagged
  `@<tag>` plus `@positive` or `@negative`. Tags have no dashes: `@pgservice`, `@urlshortener`,
  `@templateconfig` (the full list is in AUTHORING.md).
- A flow across services goes in `flows/`. New seed data goes in `setup/`, in dependency order, and must be
  idempotent for a fixed `E2E_RUN_ID`.

## What the SDLC adds
- **Name the criterion.** A scenario that proves a success criterion starts with its id:
  `Scenario: S2: another tenant can't read the template`. One criterion per scenario.
- **Tenant isolation for every endpoint added or changed.** Create the record as `ctx.tenant`, then call
  the same endpoint with headers for another tenant (`ctx.bareTenant.code`) and assert it finds nothing:
  404 or an empty list, never the record. Do the same for update and delete, and read back as the first
  tenant to show nothing changed.
- **Assert the contract.** Exact status and error `code`, as the OpenAPI file and the service doc state;
  read back after every write.
- **A known bug** gets the correct expectation, `@bug`, and a comment naming the finding; never loosen the
  assertion to make it pass.

## Run
```bash
export JAVA_HOME=<JDK 17 or 21>                       # not 25
python3 e2e-tests/env/health.py                       # is the stack up? if not: e2e-tests/env/stack.sh up -d
E2E_RUN_ID=<YOURNAME1> e2e-tests/run.sh -q -Dkarate.options="classpath:services/<dir>/<file>.feature"
e2e-tests/run.sh -q -Dkarate.options="--tags @<tag>"  # the service's whole suite, at Test
```
A service changed on this branch must be rebuilt into the stack before its scenarios mean anything:
`e2e-tests/env/stack.sh -f docker-compose.source.yml up -d --build <service>` (`e2e-tests/README.md`). Never `stack.sh down -v`; others may share the stack. Results are in
`e2e-tests/target/karate-reports/`, the HTTP log in `target/karate.log`.
