# Security Advisories

## Purpose

This document describes how security advisories for Student Exam Performance Predictor are handled. It is a disclosure and response process, not a record of a known vulnerability.

**Current status:** No verified security advisories are published by this repository through this document. This statement is not a guarantee that the software is free of vulnerabilities.

## Reporting a Potential Vulnerability

Please report suspected vulnerabilities privately. Follow the instructions in [SECURITY.md](../SECURITY.md). Do not publish exploit details, personal data, credentials or student records in a public issue.

Reports should include the affected component and version or commit, impact, reproduction steps, and any safe supporting evidence. Test only systems and data for which you have authorization.

## Triage and Disclosure Process

For each report, the maintainer should:

1. Acknowledge receipt when reasonably possible.
2. Reproduce and assess the report in a controlled environment.
3. Determine the affected versions, severity, impact and practical exploitability.
4. Identify a mitigation or fix and add regression tests where appropriate.
5. Prepare a coordinated disclosure plan with the reporter.
6. Publish a GitHub Security Advisory when a vulnerability is confirmed and disclosure is appropriate.
7. Document affected versions, fixed versions, workarounds and relevant release or commit references.
8. Close the advisory after remediation and verification, where applicable.

Do not publish sensitive exploit details before users have a reasonable opportunity to apply a fix.

## Advisory Record Template

Use this structure for a confirmed issue. Replace every placeholder with verified information; do not publish an advisory containing unverified claims.

- **Title:** [Concise vulnerability title]
- **GHSA ID:** [GitHub-assigned identifier, if applicable]
- **Status:** [Under investigation / Confirmed / Patched / Closed]
- **Affected versions or commits:** [Verified range]
- **Fixed version or commit:** [Verified fix]
- **Severity:** [Assessed severity and rationale]
- **Affected component:** [File, workflow, dependency or feature]
- **Impact:** [Evidence-based description]
- **Mitigation:** [Practical steps users can take]
- **Remediation:** [Fix and regression-test references]
- **Disclosure date:** [Date]
- **Acknowledgement:** [Reporter attribution, only with consent]

## Project-Specific Security Considerations

This project is a static browser-based educational prototype. Its default training data is synthetic, and batch CSV analysis is intended to run in the browser.

Security reviews should pay particular attention to:

- Validation of imported CSV values and file sizes.
- Safe handling and validation of model and metrics JSON artifacts.
- Avoiding unsafe HTML insertion when displaying imported or generated values.
- Dependency updates and GitHub Actions workflow permissions.
- Preventing secrets from being committed to the repository.
- Avoiding collection or exposure of identifiable student information.

The application must not be represented as suitable for consequential decisions about real students. Do not submit real student records when reporting a vulnerability.

## Important

This document does not certify that the repository has undergone a professional security audit, does not claim that vulnerabilities have been found or fixed, and does not replace GitHub's Security Advisories feature. GitHub assigns advisory identifiers and manages the publication workflow for actual advisories.
