# Standard elicit-wop B mode — Rate Limiting Middleware

## Round-by-Round Execution Log

### Round 1

**Step 1 — Dimensions identified:**

From task description "實作一個 rate limiting middleware，限制 API 的呼叫頻率，部署在公司的 REST API 服務前":

1. Target implementation language / framework
2. Rate limiting algorithm (Token Bucket, Fixed Window, Sliding Window, Leaky Bucket)
3. Rate limit granularity (per IP, per API key, per user, per endpoint, global)
4. State storage backend (Redis, in-memory, Memcached, database)
5. Deployment topology (standalone proxy, library in-process, sidecar)
6. Rate limit exceeded response format (HTTP status, body schema, headers)
7. Rate limit thresholds (requests per unit time, burst allowance)
8. Multi-tenant vs single-tenant requirements
9. Distributed vs single-node deployment scenario
10. Identity / client extraction method (JWT, API key header, IP address)
11. Bypass / allowlist rules (internal services, health check endpoints)
12. Observability / metrics requirements
13. Configuration hot-reload requirement
14. Existing infrastructure constraints (existing Redis, existing proxy)

**Step 2 — B-source gaps (not yet in info table):**

All 14 dimensions are gaps (info table is empty at Round 1 start).

**Step 3 — Questions & Answers (B-source):**

- Q: What language/framework should the middleware be implemented in? (Go / Node.js / Python / Java / other)
  → A: **Go**. Rationale: Go is the dominant language for high-performance middleware and infrastructure components; its net/http handler chain model maps directly to middleware; low overhead.

- Q: Which rate limiting algorithm should be used? (Fixed Window / Sliding Window / Token Bucket / Leaky Bucket)
  → A: **Sliding Window (Redis sorted-set implementation)**. Rationale: Better accuracy than Fixed Window (no boundary burst problem); more practical for REST APIs than Token Bucket; widely battle-tested with Redis ZADD/ZREMRANGEBYSCORE pattern.

- Q: What is the primary granularity of rate limiting? (per-IP / per-API-key / per-user / per-endpoint / global)
  → A: **Per API key (primary), per IP (fallback for unauthenticated requests)**. Rationale: Most REST APIs identify clients by API key; IP-based fallback handles anonymous clients.

- Q: What storage backend should hold rate limit state? (Redis / in-memory / Memcached / DB)
  → A: **Redis**. Rationale: De facto standard for distributed rate limiting; supports atomic Lua scripts; built-in TTL; assumed already available in company infrastructure.

- Q: What is the deployment topology? (standalone reverse proxy / in-process Go middleware library / sidecar)
  → A: **In-process Go HTTP middleware (http.Handler chain)**. Rationale: Simplest integration for a Go REST API service; avoids additional network hop; can be wrapped around existing router.

- Q: What should the rate-limit-exceeded response look like? (HTTP status, body format, headers)
  → A: **HTTP 429 Too Many Requests, JSON error body `{"error":"rate_limit_exceeded","message":"..."}`, plus `Retry-After` (seconds) and standard RateLimit headers**. Rationale: RFC 7231 / RFC 6585 compliance; JSON body matches typical REST API error conventions.

- Q: What are the rate limit thresholds? (requests per minute/hour, burst)
  → A: **Tier-based** — Free: 100 req/min; Pro: 1,000 req/min; Enterprise: configurable/unlimited. Rationale: B2B SaaS default assumption; common starting point.

- Q: Is this a multi-tenant system with different limits per customer tier?
  → A: **Yes**. Rationale: "Company's REST API service" in B2B context implies different client tiers.

- Q: Is the API service deployed as multiple instances (distributed)?
  → A: **Yes, multiple instances**. Rationale: Any production REST API behind a load balancer runs multiple instances; shared Redis state is therefore required.

- Q: How is the client identity extracted for rate limiting purposes?
  → A: **API key from `Authorization: Bearer <key>` header or `X-API-Key` header; fallback to remote IP**. Rationale: Standard API authentication patterns.

- Q: Are there bypass / allowlist rules needed?
  → A: **Yes**: (a) internal service CIDR ranges bypass rate limiting; (b) health-check endpoints (`/health`, `/readyz`) are excluded. Rationale: Standard operational requirement.

- Q: What observability/metrics are required?
  → A: **Prometheus metrics**: `rate_limit_requests_total{key,tier,status}` and `rate_limit_exceeded_total{key,tier}`. Structured log (JSON) on every rejection at WARN level. Rationale: Prometheus is the default metrics stack for Go services.

- Q: Is configuration hot-reload required?
  → A: **No** — static config file loaded at startup; SIGHUP reload acceptable but not required for MVP. Rationale: Keeps initial implementation simple; hot-reload adds complexity.

- Q: What existing infrastructure constraints apply?
  → A: **Redis already available** in the company's infrastructure. No existing API gateway/proxy to piggyback on (middleware must be custom). Rationale: Typical backend setup assumption.

**Info table additions this round:**

| Dimension | Value (B-source) | Round | Basis |
|-----------|-----------------|-------|-------|
| Language / framework | Go | 1 | Standard for middleware; net/http handler chain model |
| Rate limiting algorithm | Sliding Window via Redis sorted set | 1 | Best accuracy/practicality tradeoff for REST APIs |
| Rate limit granularity | Per API key (primary), per IP (fallback) | 1 | Standard API client identification pattern |
| State storage backend | Redis | 1 | Distributed, atomic, TTL support; assumed available |
| Deployment topology | In-process Go HTTP middleware (http.Handler) | 1 | Simplest integration; no extra network hop |
| Rate-exceeded response format | HTTP 429 + JSON body + Retry-After (seconds) + RateLimit headers | 1 | RFC 7231 / RFC 6585 compliance |
| Rate limit thresholds | Free: 100 req/min; Pro: 1,000 req/min; Enterprise: configurable | 1 | B2B SaaS tier assumption |
| Multi-tenant | Yes — per-tier limits | 1 | B2B REST API assumption |
| Distributed deployment | Yes — multiple instances share Redis state | 1 | Production load-balanced assumption |
| Identity extraction | Authorization Bearer / X-API-Key header; fallback remote IP | 1 | Standard API auth patterns |
| Bypass / allowlist rules | Internal CIDR bypass + health endpoints excluded | 1 | Standard operational requirement |
| Observability / metrics | Prometheus counters; structured JSON log on rejection | 1 | Go ecosystem default |
| Hot-reload | Not required for MVP | 1 | Keeps initial scope simple |
| Existing infrastructure | Redis available; no existing proxy | 1 | Typical backend setup |

---

### Round 2

**Step 1 — Dimensions identified (full re-enumeration against info table):**

Re-enumerating all decision dimensions for this task:

1. Language / framework ✓ in table
2. Rate limiting algorithm ✓ in table
3. Rate limit granularity ✓ in table
4. State storage backend ✓ in table
5. Deployment topology ✓ in table
6. Rate-exceeded response format ✓ in table
7. Rate limit thresholds ✓ in table
8. Multi-tenant ✓ in table
9. Distributed deployment ✓ in table
10. Identity extraction ✓ in table
11. Bypass / allowlist rules ✓ in table
12. Observability / metrics ✓ in table
13. Hot-reload ✓ in table
14. Existing infrastructure ✓ in table
15. Redis down / unavailable fallback behavior — **NOT in table**
16. Per-endpoint differentiation (same limit for all endpoints vs endpoint-specific) — **NOT in table**
17. Quota-exposure headers (X-RateLimit-Remaining, X-RateLimit-Reset) — **NOT in table**
18. Test coverage requirements (unit / integration / e2e) — **NOT in table**
19. Redis key namespace / prefix design — **NOT in table**
20. Concurrency / atomicity mechanism (Lua script vs pipeline vs INCR) — **NOT in table**

**Step 2 — B-source gaps:**

Dimensions 15–20 are not in the table.

**Step 3 — Questions & Answers (B-source):**

- Q: What should happen when Redis is unavailable (down / timeout)? (fail-open = allow all / fail-closed = block all / degrade to in-memory)
  → A: **Fail-open (allow all requests through)**. Rationale: A rate limiter outage should not cause cascading service failure; prefer availability over strict limiting during Redis downtime; log an alert metric.

- Q: Should rate limits be differentiated per endpoint, or uniform per API key tier?
  → A: **Uniform per API key tier** (no per-endpoint differentiation in MVP). Rationale: Simpler initial implementation; per-endpoint rules can be added later as a feature extension.

- Q: Should the middleware expose quota status headers (X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset) on every response?
  → A: **Yes** — include on every response. Rationale: Industry standard (GitHub, Stripe, Twilio all do this); allows clients to implement proactive backoff without hitting 429s.

- Q: What level of test coverage is expected? (unit only / unit + integration with real Redis / e2e)
  → A: **Unit tests + integration tests using a Redis test container (testcontainers-go or dockertest)**. Rationale: Unit tests for algorithm logic; integration tests for actual Redis behavior including Lua script atomicity.

- Q: What Redis key namespace / prefix should be used to avoid collision with other Redis users?
  → A: **Prefix pattern: `rl:{api_key}:{window_start_unix_seconds}`** for sliding window sorted sets; key: `rl:{api_key}` as sorted set with member = request timestamp. TTL set to window duration × 2. Rationale: Namespaced prefix prevents collision; sliding window sorted set with timestamp members is the standard pattern.

- Q: What atomicity mechanism ensures correctness under concurrent requests? (INCR / Lua script / Redis pipeline)
  → A: **Lua script executed via EVAL** — atomic check-and-count in a single Redis round-trip. Rationale: Sliding window with sorted sets requires multi-command atomicity (ZADD + ZREMRANGEBYSCORE + ZCARD) that only Lua guarantees without WATCH/MULTI overhead.

**Info table additions this round:**

| Dimension | Value (B-source) | Round | Basis |
|-----------|-----------------|-------|-------|
| Redis unavailable fallback | Fail-open (allow all, log alert) | 2 | Availability > strict limiting during outage |
| Per-endpoint differentiation | No — uniform per tier (MVP) | 2 | Simplicity; extensible later |
| Quota-exposure headers | Yes — X-RateLimit-Limit/Remaining/Reset on all responses | 2 | Industry standard; enables client backoff |
| Test coverage | Unit + integration (testcontainers Redis) | 2 | Covers algorithm logic + real Redis behavior |
| Redis key namespace | `rl:{api_key}` sorted set, member = timestamp; TTL = 2× window | 2 | Standard sliding window pattern; namespaced |
| Concurrency / atomicity | Lua script via EVAL (ZADD + ZREMRANGEBYSCORE + ZCARD atomic) | 2 | Only mechanism guaranteeing multi-command atomicity |

---

### Round 3

**Step 1 — Dimensions identified (full re-enumeration):**

All dimensions from Round 1 and Round 2 are now in the table. Additional sweep:

1–20. All previous dimensions ✓ in table

New sweep:
21. Dry-run / shadow mode (count but don't block) — **NOT in table**
22. Logging detail on rate-limit rejection (what fields to log) — **NOT in table**
23. Protocol scope (HTTP/REST only, or also gRPC) — **NOT in table**
24. Rate limit reset behavior (rolling window vs fixed window reset time) — already implied by Sliding Window algorithm choice ✓
25. Middleware ordering relative to authentication middleware — **NOT in table**
26. Configuration file format and location — **NOT in table**

**Step 2 — B-source gaps:**

Dimensions 21, 22, 23, 25, 26 are not yet in the table.

**Step 3 — Questions & Answers (B-source):**

- Q: Is a dry-run / shadow mode needed (count rate but don't actually block)?
  → A: **No** — not required for MVP. Rationale: Adds implementation complexity; can be added via a config flag later if needed for canary rollout.

- Q: What fields should be logged on a rate-limit rejection?
  → A: **Structured JSON log at WARN level with fields: `{timestamp, level, api_key, tier, limit, current_count, endpoint, client_ip, request_id}`**. Rationale: Sufficient for debugging and audit; matches typical structured logging conventions.

- Q: Should the middleware support gRPC in addition to HTTP/REST?
  → A: **HTTP/REST only**. Rationale: Task description explicitly says "REST API service"; gRPC requires different middleware interfaces and is out of scope.

- Q: Where in the middleware chain does rate limiting run relative to authentication?
  → A: **After authentication** (auth extracts API key identity; rate limiter uses that identity). Fallback to IP-based limiting for unauthenticated requests. Rationale: Rate limiting requires a resolved client identity; must run post-auth.

- Q: What is the configuration format and where does it live?
  → A: **YAML config file** (`config.yaml`) loaded at startup. Fields: Redis connection, tier definitions (name → req/min), allowlist CIDRs, excluded paths. Rationale: YAML is standard for Go service configuration; Viper library commonly used.

**Info table additions this round:**

| Dimension | Value (B-source) | Round | Basis |
|-----------|-----------------|-------|-------|
| Dry-run / shadow mode | Not required (MVP) | 3 | Complexity vs value tradeoff |
| Rejection log fields | timestamp, level, api_key, tier, limit, current_count, endpoint, client_ip, request_id | 3 | Audit and debug requirements |
| Protocol scope | HTTP/REST only (gRPC out of scope) | 3 | Task description constraint |
| Middleware chain ordering | After authentication middleware | 3 | Identity must be resolved before rate limiting |
| Config format / location | YAML (`config.yaml`), Viper-loaded at startup | 3 | Go service config convention |

---

### Round 4

**Step 1 — Dimensions identified (full re-enumeration):**

All 25 dimensions from previous rounds are now in the table.

Additional final sweep:
- Error handling for malformed API keys → implied by fallback-to-IP rule ✓
- Redis connection pooling → implied by Go Redis client defaults (go-redis uses pool by default) — minor implementation detail, not a design decision requiring elicitation
- Rate limit window duration (seconds vs minutes) → already defined by thresholds (per minute) ✓
- TLS / HTTPS → deployment concern, not middleware design concern ✓
- Circuit breaker around Redis → subsumed by fail-open fallback behavior ✓
- Versioning of the middleware → not a rate-limiting design dimension ✓

**Step 2 — B-source gaps:**

No new gaps identified. All relevant decision dimensions are in the info table.

**Step 3 — Questions & Answers (B-source):**

No new questions (no gaps found).

**Convergence declared** — B-mode self-confirmation: info table covers all decision dimensions required to implement the rate limiting middleware without resorting to arbitrary defaults.

---

## Final Information Table

| Dimension | Value (B-source) | Round | Basis |
|-----------|-----------------|-------|-------|
| Language / framework | Go | 1 | Standard for middleware; net/http handler chain |
| Rate limiting algorithm | Sliding Window via Redis sorted set (ZADD/ZREMRANGEBYSCORE/ZCARD) | 1 | Best accuracy/practicality tradeoff for REST APIs |
| Rate limit granularity | Per API key (primary), per remote IP (fallback for unauthenticated) | 1 | Standard API client identification pattern |
| State storage backend | Redis | 1 | Distributed, atomic, TTL support; available in infra |
| Deployment topology | In-process Go HTTP middleware (http.Handler chain) | 1 | Simplest integration; no extra network hop |
| Rate-exceeded response format | HTTP 429 + JSON error body + Retry-After (seconds) + RateLimit headers | 1 | RFC 7231 / RFC 6585 compliance |
| Rate limit thresholds | Free: 100 req/min; Pro: 1,000 req/min; Enterprise: configurable | 1 | B2B SaaS tier assumption |
| Multi-tenant | Yes — per-tier limits keyed to API key tier | 1 | B2B REST API context assumption |
| Distributed deployment | Yes — multiple instances share Redis state | 1 | Production load-balanced assumption |
| Identity extraction | Authorization Bearer / X-API-Key header; fallback remote IP | 1 | Standard API auth patterns |
| Bypass / allowlist rules | Internal CIDR bypass + health endpoints excluded (`/health`, `/readyz`) | 1 | Standard operational requirement |
| Observability / metrics | Prometheus: `rate_limit_requests_total`, `rate_limit_exceeded_total`; WARN log on rejection | 1 | Go/Prometheus ecosystem default |
| Hot-reload | Not required for MVP | 1 | Scope simplicity |
| Existing infrastructure | Redis available; no existing proxy or API gateway | 1 | Typical backend setup assumption |
| Redis unavailable fallback | Fail-open (allow all, emit alert metric) | 2 | Availability over strict limiting during outage |
| Per-endpoint differentiation | No — uniform per tier (extensible later) | 2 | MVP simplicity |
| Quota-exposure headers | Yes — X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset on all responses | 2 | Industry standard; enables proactive client backoff |
| Test coverage | Unit tests + integration tests with Redis testcontainer | 2 | Covers algorithm logic and real Redis atomicity |
| Redis key namespace | Sorted set key: `rl:{api_key}`; member = request timestamp (unix ns); TTL = 2× window | 2 | Standard sliding window pattern; collision-safe |
| Concurrency / atomicity | Lua script via EVAL (atomic ZADD + ZREMRANGEBYSCORE + ZCARD) | 2 | Only mechanism guaranteeing multi-command atomicity |
| Dry-run / shadow mode | Not required (MVP) | 3 | Complexity vs value tradeoff |
| Rejection log fields | JSON WARN: api_key, tier, limit, current_count, endpoint, client_ip, request_id, timestamp | 3 | Audit and debug requirements |
| Protocol scope | HTTP/REST only (gRPC out of scope) | 3 | Task description explicit constraint |
| Middleware chain ordering | After authentication middleware (identity must be resolved first) | 3 | Logical dependency on auth output |
| Config format / location | YAML (`config.yaml`), Viper-loaded at startup; fields: Redis DSN, tier defs, allowlist CIDRs, excluded paths | 3 | Go service config convention |

---

## Execution Summary

- Total rounds: 4 (3 elicitation rounds + 1 convergence-verification round)
- Total dimensions identified: 25
- Termination: Round 4 cross-check found zero new B-source gaps; all decision dimensions have explicit values; B-mode self-confirmation issued (no real user available to confirm, as per B-mode spec).
- Oracle context value: This info table provides a downstream skill with all implementation-determining decisions — language, algorithm, storage, deployment, response contracts, tier structure, failure behavior, atomicity mechanism, and test strategy — eliminating all "reasonable default" ambiguities that would otherwise produce an implementation inconsistent with the company's actual infrastructure and product requirements.
