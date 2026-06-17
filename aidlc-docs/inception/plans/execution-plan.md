# Execution Plan — URL Shortener (linkz)

## Detailed Analysis Summary

### Change Impact Assessment
- **User-facing changes**: Yes — a web page (HTML form) to shorten URLs and view the short link.
- **Structural changes**: Yes (greenfield) — a new single-service application is created from scratch.
- **Data model changes**: Yes — one new `links` table (code, long URL, visit count, created timestamp).
- **API changes**: Yes (new) — `POST` to create a short link, `GET /<code>` to redirect.
- **NFR impact**: Minimal — local-only single-process app; no performance/security/scalability targets. All AI-DLC extensions opted out.

### Risk Assessment
- **Risk Level**: Low
- **Rollback Complexity**: Easy (new isolated project, local only)
- **Testing Complexity**: Simple (core logic is small and deterministic)

## Workflow Visualization

```mermaid
flowchart TD
    Start(["User Request"])

    subgraph INCEPTION["INCEPTION PHASE"]
        WD["Workspace Detection - COMPLETED"]
        RE["Reverse Engineering - SKIP"]
        RA["Requirements Analysis - COMPLETED"]
        US["User Stories - SKIP"]
        WP["Workflow Planning - COMPLETED"]
        AD["Application Design - SKIP"]
        UG["Units Generation - SKIP"]
    end

    subgraph CONSTRUCTION["CONSTRUCTION PHASE"]
        FD["Functional Design - EXECUTE"]
        NFRA["NFR Requirements - SKIP"]
        NFRD["NFR Design - SKIP"]
        ID["Infrastructure Design - SKIP"]
        CG["Code Generation - EXECUTE"]
        BT["Build and Test - EXECUTE"]
    end

    subgraph OPERATIONS["OPERATIONS PHASE"]
        OPS["Operations - PLACEHOLDER"]
    end

    Start --> WD
    WD --> RA
    RA --> WP
    WP --> FD
    FD --> CG
    CG --> BT
    BT --> End(["Complete"])

    style WD fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style RA fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style WP fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style FD fill:#FFA726,stroke:#E65100,stroke-width:3px,stroke-dasharray: 5 5,color:#000
    style CG fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style BT fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style RE fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style US fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style AD fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style UG fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style NFRA fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style NFRD fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style ID fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style OPS fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style INCEPTION fill:#BBDEFB,stroke:#1565C0,stroke-width:3px,color:#000
    style CONSTRUCTION fill:#C8E6C9,stroke:#2E7D32,stroke-width:3px,color:#000
    style OPERATIONS fill:#FFF59D,stroke:#F57F17,stroke-width:3px,color:#000
    style Start fill:#CE93D8,stroke:#6A1B9A,stroke-width:3px,color:#000
    style End fill:#CE93D8,stroke:#6A1B9A,stroke-width:3px,color:#000

    linkStyle default stroke:#333,stroke-width:2px
```

### Text Alternative (always included)
```
INCEPTION PHASE
- Workspace Detection ....... COMPLETED
- Reverse Engineering ....... SKIP (greenfield)
- Requirements Analysis ..... COMPLETED
- User Stories .............. SKIP (single persona, simple app)
- Workflow Planning ......... COMPLETED
- Application Design ........ SKIP (single small service)
- Units Generation ......... SKIP (single unit of work)

CONSTRUCTION PHASE
- Functional Design ........ EXECUTE (data model + business rules)
- NFR Requirements ......... SKIP (local-only, no NFR targets)
- NFR Design ............... SKIP (depends on NFR Requirements)
- Infrastructure Design .... SKIP (local machine only)
- Code Generation .......... EXECUTE (always)
- Build and Test ........... EXECUTE (always)

OPERATIONS PHASE
- Operations ............... PLACEHOLDER
```

## Phases to Execute

### 🔵 INCEPTION PHASE
- [x] Workspace Detection (COMPLETED)
- [x] Reverse Engineering (SKIPPED — greenfield, no existing code)
- [x] Requirements Analysis (COMPLETED)
- [x] User Stories (SKIPPED — single persona, no acceptance-criteria complexity)
- [x] Workflow Planning (IN PROGRESS)
- [ ] Application Design — **SKIP**
  - **Rationale**: A single small service with no multi-component architecture or service layer to define.
- [ ] Units Generation — **SKIP**
  - **Rationale**: The whole app is one cohesive unit of work; no decomposition needed.

### 🟢 CONSTRUCTION PHASE
- [ ] Functional Design — **EXECUTE**
  - **Rationale**: New `links` data model plus business rules (random base62 code generation, collision retry, URL validation, duplicate detection, visit counter) benefit from being designed before coding.
- [ ] NFR Requirements — **SKIP**
  - **Rationale**: Local single-process app; no performance/security/scalability requirements. Tech stack already chosen (FastAPI + SQLite). All extensions opted out.
- [ ] NFR Design — **SKIP**
  - **Rationale**: NFR Requirements skipped.
- [ ] Infrastructure Design — **SKIP**
  - **Rationale**: Runs on the local machine only; no cloud/deployment infrastructure.
- [ ] Code Generation — **EXECUTE** (ALWAYS)
  - **Rationale**: Implementation planning and code generation for the single unit.
- [ ] Build and Test — **EXECUTE** (ALWAYS)
  - **Rationale**: Build, run, and test the application locally.

### 🟡 OPERATIONS PHASE
- [ ] Operations — PLACEHOLDER

## Units of Work
- **Single unit**: `url-shortener-service` (FastAPI app + SQLite store + web form + tests)

## Estimated Timeline
- **Total stages to execute**: 3 (Functional Design → Code Generation → Build and Test)
- **Estimated Duration**: Short — a focused single-unit build.

## Success Criteria
- **Primary Goal**: A working local URL shortener: paste a long URL on a web page, get a short code, and visiting the code redirects to the original.
- **Key Deliverables**: FastAPI app, SQLite persistence, HTML form page, automated tests, run/build instructions.
- **Quality Gates**:
  - Create + redirect round-trip works end to end.
  - Invalid URLs are rejected with a clear message.
  - Visit counter increments per redirect.
  - Re-submitting an existing long URL returns the existing code.
  - Automated tests pass.
