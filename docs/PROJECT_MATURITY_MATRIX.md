# Portfolio maturity matrix

**Audit snapshot:** 28 November 2026. This is a portfolio communication aid, not a certification or production-readiness attestation.

## How to read the levels

| Level | Meaning | Evidence required |
|---|---|---|
| Concept / research | Architecture, design, learning material or a proposed workflow | Clear scope, assumptions and limitations |
| Prototype / learning lab | A runnable or interactive demonstration with synthetic or sanitized data | Setup instructions, bounded scope and explicit non-production limitations |
| CI-verified prototype | Prototype with a recorded successful latest GitHub Actions run at the audit snapshot | Successful workflow run; this does not establish security, reliability under load or production readiness |
| Production-ready | Not assigned by this portfolio snapshot | Requires independent security, privacy, operational, resilience, support and deployment evidence |

## Selected flagship projects

| Project | Portfolio level | Evidence and qualification |
|---|---|---|
| OPSFORGE | Prototype / local MVP | README describes a local MVP, synthetic demo data, deterministic default provider and dry-run integrations. It explicitly lists missing authentication and multi-user controls. |
| ACC Agent Gate | CI-verified prototype | Latest observed CI passed on Python 3.11 and 3.12 after adding eight synthetic golden policy cases. Repository includes tests and governance-oriented controls. No production integration is implied. |
| Safe-to-Send 01–28 | CI-verified prototypes | Latest observed Actions runs passed for all 28 repositories; each has a test directory. Individual episode scope and limitations remain authoritative. |
| Campaign v8 Preflight Agent | CI-verified prototype | Latest observed Actions run passed; synthetic/readiness checks do not execute a live campaign release. |
| Handoff Gate | CI-verified prototype | Latest observed Actions run passed; treat GO/HOLD/BLOCK output as a review aid, not production authorization. |
| AI Readiness Calculator | CI-verified prototype | Latest observed Actions run passed; assessment scores are indicative, not an independent audit. |
| Campaign Frameworks Atlas | Interactive reference prototype | Static site and toolkit structure observed; simulated records and configurations are illustrative, not live client results. |
| Customer 360 Intelligence | Streamlit learning lab / prototype | Latest observed Actions run passed; README describes synthetic data and platform-neutral contracts, not a live AEP connection. |
| Aegis Studio | CI-verified prototype | The earlier failure was traced to MarkItDown DOCX conversion. DOCX extraction now uses python-docx directly, with paragraph/table coverage and an explicit runtime dependency; the latest observed Actions run passed after the fix. Other deployment/security limitations remain. |
| CRM Ops AI Skills | Reusable skills library | Repository includes skills, docs and contributing guidance; no Actions runs were recorded in the audit snapshot. |
| ResearchPilot AI | Early-stage concept / prototype | Repository currently has a minimal README/assets structure; no Actions runs or recognized licence metadata were observed in the audit snapshot. |
| Email 2030 Showcase | Modular showcase / prototype | Repository contains multiple demonstration modules and a test script; no Actions runs were recorded in the audit snapshot. |
| Klaviyo Growth Intelligence | Application prototype | Next.js/React/Supabase project structure and lockfile observed; latest recorded workflow passed. No live production service integration is certified by this audit. |

## Audit exceptions to track

- **Aegis Studio:** the earlier failure was traced to MarkItDown's DOCX converter rejecting a generated in-memory DOCX fixture. DOCX extraction now uses python-docx directly; paragraph and table extraction are tested, and the latest Actions run passed.
- **No recorded Actions runs:** `crm-ops-ai-skills`, `researchpilot-ai`, and `email-2030-showcase`.
- **Licence metadata gaps:** `campaign-frameworks-atlas`, `researchpilot-ai`, and `klaviyo-growth-intelligence` did not return a recognized licence in the repository metadata. Confirm ownership and intended reuse before adding a licence.
- **Deployment verification:** repository homepage metadata and workflow success do not prove that a hosted page or Streamlit application is currently healthy. Verify deployments separately.

## Operating rules

1. Keep existing repositories independent until a measured maintenance case justifies consolidation.
2. Use synthetic or sanitized data in public demos and CI fixtures.
3. Never describe a passing CI run as production readiness.
4. A human approval is a recorded decision; it is not by itself authorization to execute an external action.
5. Review each repository's own README, licence, security guidance and limitations before reuse.
6. Reassess maturity when a material release, security review, deployment validation or test status changes.

**Last reviewed:** 28 November 2026. Update this document when the evidence changes; do not infer maturity from project branding alone.
