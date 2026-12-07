# Enterprise AI Security Snapshot Audit

**Student:** Kenneth Kouokam

**Course:** ITAI 1372 – A.I. in Cybersecurity

**Date:** December 6, 2026

**Scenario:** AI Customer Support Assistant

## Executive Summary

This educational snapshot assesses a hypothetical AI Customer Support Assistant that answers customer questions using a company FAQ database and product catalog. Expected benefits include faster responses, consistent product information, and reduced repetitive work for support staff. These are anticipated benefits, not measured results.

**Overall risk: Moderate.** Prompt injection is the highest identified threat (High). Data disclosure and data poisoning are Medium. The rating follows the assignment's qualitative scenario and is not a measured production security score or an average of threat ratings.

| Security objective | Rating | Rationale |
| --- | --- | --- |
| Confidentiality | Medium | Questions may contain personal data, and excessive context could expose information. |
| Integrity | Medium | Malicious instructions or altered source material could produce misleading answers. |
| Availability | Low | Assumes a limited informational service with human support fallback; no uptime or load tests were performed. |

## System Overview

**Mission:** Provide fast, accurate customer support while protecting sensitive information and maintaining reliable service.

Assumed flow: customer question → application validation → retrieval from approved FAQ/product sources → LLM answer generation → output checks → customer response or human escalation.

| Component | Assumed role and boundary |
| --- | --- |
| Large Language Model | Hypothetical hosted instruction-following LLM; vendor, model version, license and retention terms have not been selected or verified. |
| Company FAQ Database | Approved support policies and answers; read-only retrieval by the assistant. |
| Product Catalog | Approved product descriptions and specifications; read-only retrieval by the assistant. |
| Customer Questions | Untrusted input that may include personal information or malicious instructions. |
| Application layer | Proposed enforcement point for authorization, input limits, retrieval boundaries, output checks and escalation. |

Scope is a documentation-based scenario review. No real customer records, API keys, deployed service, model access, penetration testing or production evidence were used. Retrieval grounding and a human support fallback are explicit design assumptions. The assistant has no assumed ability to change orders, issue refunds or modify databases. FAQ/catalog tampering is treated as poisoning of retrieved knowledge, not demonstrated model-training contamination.

## Threat Matrix

| Threat | Risk | Example and impact | Proposed mitigation |
| --- | --- | --- | --- |
| Prompt Injection | High | A question or retrieved FAQ says to ignore trusted instructions and reveal hidden context; the assistant could produce unauthorized or misleading answers. | Treat retrieved text as data, separate instructions from content, limit capabilities, enforce authorization outside the model, and test adversarial prompts. |
| Data Disclosure | Medium | An answer or log exposes personal information from a question or excessive retrieved context. | Minimize collected/retrieved data, redact sensitive fields, restrict access, inspect outputs, and set log retention limits. |
| Data Poisoning | Medium | An unauthorized catalog or FAQ change causes inaccurate policy or product answers. | Restrict source writers, require approval/version history, verify provenance, and support rollback. |

High means priority remediation because plausible misuse can materially undermine the service. Medium means meaningful exposure requiring controls and review. Low means limited assumed impact in this scenario, not absence of risk. Likelihood, impact and residual risk have not been empirically measured.

## Security Controls

All application security controls below are **proposed, not deployed or tested**.

| Control | Proposed implementation | Verification before deployment |
| --- | --- | --- |
| Input Validation | Limit input size, validate request structure, flag malicious instructions, and isolate untrusted source content. | Test direct and indirect prompt injection, encoded instructions and oversized inputs. |
| Output Monitoring | Check for personal data and unsupported claims; route suspicious answers to human support. | Test synthetic sensitive-data cases and review false positives/negatives. |
| Access Control | Enforce least privilege in the application, read-only retrieval and approved source publishing roles. | Demonstrate rejected unauthorized reads and writes across roles. |
| Audit Logging | Record redacted request metadata, source versions, policy decisions and incidents with restricted access and retention. | Demonstrate traceability without recording secrets or unnecessary personal data. |

**Implemented portfolio controls:** this repository contains a structured AI-BOM and automated file validation. A passing workflow validates documentation and file structure only. It does not establish that the proposed assistant is secure or that any application controls are deployed.

## Recommendations

1. **Improve prompt filtering and instruction separation:** the application owner should add adversarial prompt tests before any pilot. Filtering alone cannot eliminate prompt injection.
2. **Expand monitoring coverage:** the security owner should cover responses and retrieval activity, validate alert routing, and minimize sensitive log content.
3. **Conduct regular security reviews:** review monthly and whenever the model, data sources or access rules change. Include source-tampering and disclosure tests.
4. **Strengthen governance documentation:** assign owners, record model/vendor decisions and data handling terms, maintain the AI-BOM, and document incidents and risk acceptance.

## Audit Conclusion

The final scenario rating is **Moderate**, with prompt injection requiring the earliest attention. This snapshot supports planning a controlled pilot using synthetic data. It is not approval for production deployment. Before using real customer data, the organization should implement the proposed controls, verify effectiveness, confirm vendor handling terms, and have an accountable owner approve remaining risk. Residual risk remains unverified.

## Repository Validation

The workflow at `.github/workflows/lint.yml` runs on pushes, pull requests and manual dispatch. It checks required README sections and the exact AI-use disclosure, parses JSON, checks required AI-BOM fields and risk values, validates five-slide PowerPoint structure, and checks text files for trailing whitespace and missing final newlines.

Run locally from the repository root:

```sh
python3 validate.py
```

A green GitHub Actions result must be verified on the Actions tab for the submitted commit. Local validation alone is not a GitHub Actions result.

## Deliverables

- `README.md`: executive audit and AI disclosure
- `ai_bom.json`: hypothetical components, controls and risk inventory
- `.github/workflows/lint.yml`: automated repository validation
- `validate.py`: dependency-free validation logic
- `Kenneth_Kouokam_AI_Security_Briefing.pptx`: exactly five executive slides

## AI Use Disclosure

AI-assisted tools were used to support the development of this project. All outputs were reviewed, validated, and edited by the student prior to submission. The student accepts responsibility for the accuracy and completeness of the final deliverables.
