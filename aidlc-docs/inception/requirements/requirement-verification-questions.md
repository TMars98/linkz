# Requirements Clarification Questions — URL Shortener (linkz)

Please answer each question by filling in the letter choice after the `[Answer]:` tag.
If none of the options match, choose the last option (Other) and describe your preference.
Let me know when you're done.

---

## Question 1
What kind of interface should users interact with to shorten URLs?

A) Web page (HTML form) — paste a URL in the browser, see the short link

B) REST API only (JSON endpoints) — no UI, for programmatic use

C) Both — a web page backed by a JSON API

D) Command-line tool (CLI)

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 2
What technology stack do you prefer for the backend?

A) Python (FastAPI or Flask)

B) Node.js / TypeScript (Express or similar)

C) Go

D) No preference — you choose what's simplest and most appropriate

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 3
Where should the URL mappings be stored?

A) SQLite (single-file database, zero setup — great for local/dev)

B) PostgreSQL or MySQL (production relational database)

C) In-memory only (simplest, but data is lost on restart — fine for a demo/PoC)

D) No preference — you choose

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 4
How should the short code be generated?

A) Random short string (e.g. 6–7 chars of [a-zA-Z0-9])

B) Sequential ID encoded as a short string (e.g. base62 of an incrementing counter)

C) Let the user optionally supply a custom alias, otherwise auto-generate

D) No preference — you choose a sensible default

X) Other (please describe after [Answer]: tag below)

[Answer]: D

## Question 5
Which features should be included in this first version? (You may pick multiple — list all letters that apply.)

A) Core only: create short link + redirect

B) Also: basic input validation (reject invalid/non-http URLs)

C) Also: click/visit counter per link

D) Also: link expiration (optional expiry date)

E) Also: duplicate detection (same long URL returns the existing code)

X) Other (please describe after [Answer]: tag below)

[Answer]: A, B, C, E

## Question 6
Where do you intend to run this?

A) Local machine only (run and test locally)

B) A single cloud server / container

C) Serverless / managed cloud (e.g. AWS Lambda, Cloud Run)

D) Not decided yet

X) Other (please describe after [Answer]: tag below)

[Answer]: A

---

# Extension Opt-In Questions

These determine which AI-DLC extension rule sets are enforced as constraints during design and code generation.

## Question: Security Extensions
Should security extension rules be enforced for this project?

A) Yes — enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)

B) No — skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)

X) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question: Resiliency Extensions
Should the resiliency baseline be applied to this project?

**What this extension is.** Enabling it applies a set of **directional, design-time best practices** for building resilient systems, derived from the **AWS Well-Architected Framework (Reliability Pillar)** and resilience-review guidance. It steers requirements, design, and code toward fault tolerance, high availability, observability, and recoverability — covering 15 practice areas across business goals, change management, observability, high availability, disaster recovery, and continuous improvement.

**What this extension is NOT.** Enabling it does **not** make your workload production-ready, nor does it certify or guarantee any availability, RTO, or RPO target. It is a **starting point** that scaffolds good resiliency decisions early — it is not a substitute for a formal **AWS Well-Architected Review** of the built system.

A) Yes — apply the resiliency baseline as directional best practices and design-time guidance (recommended for business-critical workloads)

B) No — skip the resiliency baseline (suitable for PoCs, prototypes, and experimental projects where rapid iteration matters more than reliability)

X) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question: Property-Based Testing Extension
Should property-based testing (PBT) rules be enforced for this project?

A) Yes — enforce all PBT rules as blocking constraints (recommended for projects with business logic, data transformations, serialization, or stateful components)

B) Partial — enforce PBT rules only for pure functions and serialization round-trips (suitable for projects with limited algorithmic complexity)

C) No — skip all PBT rules (suitable for simple CRUD applications, UI-only projects, or thin integration layers with no significant business logic)

X) Other (please describe after [Answer]: tag below)

[Answer]: C
