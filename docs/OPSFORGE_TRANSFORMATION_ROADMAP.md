# OPSFORGE phased transformation roadmap

**Owner:** Sangram Ghatge  
**Baseline date:** 28 November 2026  
**Operating constraints:** preserve existing repositories, prioritize free-tier tooling, use synthetic/sanitized data, and verify each change before claiming completion.

## Transformation objective

Turn the existing portfolio of independent MarTech and AI-governance projects into a coherent, evidence-led OPSFORGE ecosystem without prematurely merging repositories or representing prototypes as production systems.

## Guardrails

- Preserve existing repository names, histories, release lifecycles and public URLs.
- Do not migrate repositories into a GitHub Organization or consolidate the Safe-to-Send series during the initial phases.
- Prefer GitHub Actions, GitHub Pages, Streamlit Community Cloud and local-first workflows where they fit existing designs; do not add paid infrastructure.
- Do not activate paused PuneStack Supabase services or enable external CRM, email, SFTP, payment or deployment actions.
- Use least privilege, synthetic fixtures and explicit human approval for sensitive decisions.
- A green CI run is evidence of the checks that ran, not a production-readiness certification.

## Phased plan

### Phase 1 — Establish the baseline

**Status: complete**

Deliverables:
- Publish a portfolio maturity matrix with evidence-based levels and known exceptions.
- Publish this roadmap and the operating guardrails.
- Preserve the existing micro-repository architecture.
- Record the current audit exceptions: Aegis Studio test failure, three repositories without recorded Actions runs, and three licence metadata gaps.

Acceptance criteria:
- Documentation is committed to the portfolio repository.
- README links to the maturity matrix and roadmap.
- New documentation is fetched back from GitHub and verified.

### Phase 2 — Governance baseline and CI controls

**Status: in progress**

Deliverables:
- Define a lightweight repository baseline: README, licence/rights statement, SECURITY guidance, contribution guidance, test/build instructions and synthetic-data boundary.
- Add a reusable policy check for required repository hygiene and secret-safe configuration.
- Apply checks incrementally to flagship repositories; use warning mode before enforcement where legacy repositories need remediation.
- Add dependency update and vulnerability scanning using free GitHub-native capabilities where available.

Acceptance criteria:
- Checks produce actionable messages and do not silently pass missing controls.
- Existing workflows are not overwritten without inspecting their current behaviour.
- Rollout exceptions are documented; no mass changes that break independent projects.

### Phase 3 — Reliability and evaluation

**Status: in progress — first reliability gates verified**

Deliverables:
- Diagnose and repair Aegis Studio's failing DOCX conversion test (completed; latest Actions run passed with 28 tests and 9 deprecation warnings).
- Add deterministic golden fixtures for ACC Agent Gate (eight cases added; CI passed with 141 tests on both Python 3.11 and 3.12).
- Standardize test reports for policy decisions, fail-closed behaviour, approval boundaries and audit records.
- Add CI to repositories without recorded workflow runs where a meaningful test/build command exists.

Acceptance criteria:
- Every golden case has expected input, expected verdict, rationale and test assertion.
- Failure paths are tested, not just happy paths.
- Workflow status is re-read after fixes; no green status is claimed without a completed successful run.

### Phase 4 — Documentation and developer experience

**Status: planned**

Deliverables:
- Create a free GitHub Pages documentation hub or improve the existing portfolio site as a single navigation layer.
- Link each module to its own repository, maturity level, setup instructions, limitations and demo.
- Add Architecture Decision Records for significant choices, starting with PuneStack's paused backend and OPSFORGE's local-first design.
- Keep canonical technical documentation in the owning repository.

Acceptance criteria:
- Links are checked against actual repository paths.
- Demo status is explicitly labelled as verified, unverified or unavailable.
- No project is described as live or production-ready without supporting evidence.

### Phase 5 — OPSFORGE Core and orchestrator demonstration

**Status: planned**

Deliverables:
- Define stable module contracts before adding dependencies or consolidating code.
- Build a bounded end-to-end demonstration: Signal Intake → ACC Agent Gate → Safe-to-Send preflight → Human Approval → Audit Evidence.
- Keep external execution disabled; show proposed actions as dry-run outputs.
- Use the existing local OPSFORGE runtime as the initial integration point where practical.

Acceptance criteria:
- Each module can still be run independently.
- Integration uses versioned input/output contracts.
- A blocked or failed policy check cannot be bypassed silently.
- Approval, rejection and override paths are auditable.
- Demonstration data is synthetic and no paid service is required.

## 30–60–90 day sequencing

| Window | Focus | Exit milestone |
|---|---|---|
| Days 1–30 | Baseline, governance policy, CI remediation | Maturity matrix, repo standards and first enforcement checks |
| Days 31–60 | Golden tests, dependency hygiene, ADRs, docs hub | Repeatable quality evidence and clear architecture decisions |
| Days 61–90 | OPSFORGE Core contracts and orchestrator demo | One end-to-end governed workflow with external actions disabled |

## Current audit baseline

The initial 28 November 2026 review covered 39 repositories previously updated: 28 Safe-to-Send episodes and 11 other standalone projects. It observed 36 successful latest workflow runs, one failed run (Aegis Studio), and three repositories with no recorded Actions runs. The Aegis DOCX failure has since been fixed and the latest workflow passed. Three repositories had no recognized licence metadata. These counts are point-in-time snapshots and should be refreshed before each release decision.

See [Portfolio maturity matrix](PROJECT_MATURITY_MATRIX.md) for project-level qualifications.

## Change log

- 2026-11-28: Initial phased transformation plan and maturity baseline published.


## Verified execution evidence — 28 November 2026

- OPSFORGE repository governance workflow: passed.
- OPSFORGE existing unit-test workflow: passed.
- ACC Agent Gate CI: 141 tests passed on Python 3.11 and 141 passed on Python 3.12 after adding the eight golden policy cases.
- Aegis Studio test workflow: 28 tests passed after replacing the failing DOCX conversion path with python-docx paragraph/table extraction.
- PuneStack ADR-001: committed and fetched back from GitHub; no backend was resumed.

Warnings remain in Aegis Studio's test output, including a NumPy timedelta deprecation warning. Treat warning cleanup as a follow-up rather than claiming a warning-free build.
