---
name: digit3-service-conventions
description: How Java code is written in digit3's Spring Boot services and libraries — layering, the header-based /v3 API, tracer errors, tenancy with tenant-migration (including off-request threads), Kafka through tracer's PubSubClient, digit-client bean names, Redis caching, and the build commands. Use whenever creating or changing Java, pom.xml or application.properties under src/services/** or src/libraries/**.
---

# digit3 service conventions (Java 25, Spring Boot 4.0.x)

These are the conventions that hold across services. **The service's own `CLAUDE.md` wins** where it
says otherwise, and the library `CLAUDE.md` files (`src/libraries/{tracer,tenant-migration,digit-client}/`)
are the reference for each library. Read the ones the change touches before writing code.

## Shape of a service
- A standalone Maven project: run `mvn` inside `src/services/<svc>`; no parent aggregator, no `mvnw`.
  JDK 25, except mdms-v2 (Spring Boot 3.2, JDK 17).
- One context path per service, set by `server.servlet.context-path` in `application.properties`
  (`/billing`, `/idgen`, `/workflow`, `/accounts`, `/employee-java`, `/individuals`, ...). Routes are
  `<context>/v3/...`; most services also expose `/v3/canonical/...` twins that carry `RequestMetadata` in
  the body. Change both together.
- Layering: controllers call only the service layer. Service methods orchestrate through small, named
  methods over repositories, clients, validators and enrichers: validate, enrich, call other services,
  persist, publish.
- A service reads and joins only the tables its own migrations create. For anything else, call the
  owning service's API.

## Requests
- Identity comes from gateway headers: `X-Tenant-ID`, `X-User-ID` (some code spells `X-Tenant-Id`;
  header names are case-insensitive). Kong and Keycloak authenticate; services never parse or verify JWTs.
- New APIs are header-based. Some older code (workflow, registry, localization, mdms-v2) still carries
  `RequestInfo`; match the service you're in rather than mixing the two.
- Every string field in a request model gets `@Size(min, max)` matching its column, plus the
  `@NotBlank`/`@Pattern` the OpenAPI file states. The OpenAPI file carries the same `maxLength`.

## Errors
- tracer's `org.digit.tracer.error.ExceptionAdvise` answers with a bare array
  `[{code, message, description?, params?}]`; throw `org.digit.tracer.model.CustomException` with a code.
  Don't add an envelope. Error code families differ by service (UPPER_SNAKE, `ValidationError`/`NotFound`,
  `OTP.*`): use the family of the service you're in, and the codes its OpenAPI file lists.

## Tenancy
- Filter **every** read and write by the tenant, including cache keys (tenant first), Kafka payloads and
  background work. A missing filter is a cross-tenant leak even behind the gateway (F-001).
- With tenant-migration's schema-per-tenant mode on, the request's schema is set for you. Work off the
  request thread (`@Scheduled`, consumers, `@Async`, parallel streams) silently uses `public` unless it's
  wrapped: `try (var s = TenantContext.open(tenantId)) { ... }`.
- `digit.tenant-migration.schema-table` (`<svc>_schema`) must equal the `-table` that the service's
  `db/migrate.sh` passes. Schema changes: the `flyway-migration` skill.

## Events, other services, cache
- Publish and subscribe through tracer's `PubSubClient`, as almost every service does; registry's own
  Kafka listener is the exception, not the pattern. Create and update events go to separate topics whose
  names come from env vars.
- digit-client already registers beans named `accountClient`, `billingClient`, `boundaryClient`,
  `employeeClient`, `filestoreClient`, `idGenClient`, `individualClient`, `mdmsClient`,
  `notificationClient`, `otpClient`, `registryClient` and `workflowClient`. A service's own client class
  needs a different bean name, or startup fails on the collision.
- Cache in Redis only, cache-aside, keys starting with the tenant, and evict the affected entries on every
  create, update and delete. Read a cached value once into a local variable; reading the key twice races
  with eviction.
- Prefer what tracer already provides (errors, pub/sub, HTTP clients, context propagation, observability)
  over a custom version. Never add a library without the person's explicit approval and an
  Apache-2.0-compatible licence; `scripts/sdlc/check.py` fails on a dependency new to the repo that the
  plan doesn't record as approved.

## Build and test
```bash
cd src/services/<svc>
mvn -B -q test                  # unit tests
mvn -B -q package -DskipTests   # the jar
# image, from the repo root:
docker build -f build/maven/Dockerfile --build-arg WORK_DIR=src/services/<svc> .
```
Libraries come from Nexus as `*-SNAPSHOT`; versions differ by service, so check the pom before assuming
a library's behaviour, and remember a library change needs a publish before services see it (`mvn -U`).
Tests: write the test the plan's Proof names before the code, see it fail, then make it pass. For every
endpoint added or changed, one test calls it as another tenant and gets nothing of the first tenant's.
