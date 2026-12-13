# Security Policy

## Supported Versions

This repository is an educational prototype. Security fixes are applied to the current default branch (`main`). Older commits, forks and deployed copies are not guaranteed to receive updates.

| Version | Supported |
| --- | --- |
| Latest code on `main` | Yes |
| Older commits and releases | No |

## Reporting a Vulnerability

Please do not disclose suspected vulnerabilities in a public issue, pull request, discussion or social-media post.

Use GitHub's **Report a vulnerability** option in the repository's Security tab to submit a private vulnerability report, if private vulnerability reporting is enabled. If that option is unavailable, contact the repository maintainer privately through the contact links on the maintainer's GitHub profile:

https://github.com/prasiddhij

Include, where possible:

- A concise description of the issue and its potential impact.
- The affected file, component, commit or deployed page.
- Clear reproduction steps or a minimal proof of concept.
- Any relevant logs or screenshots, with personal data and secrets removed.
- A suggested mitigation, if known.

Please allow the maintainer reasonable time to investigate and prepare a fix before making details public. Do not access, modify, delete or download data that is not yours while investigating. Do not conduct denial-of-service testing, social engineering, or tests against systems or accounts without authorization.

## Scope and Security Notes

The project is a static, browser-based educational application. Its machine-learning dataset is synthetic by default. CSV batch analysis is intended to run locally in the user's browser.

- Do not upload real student records, names, contact details, student IDs, grades linked to identifiable people, or other sensitive personal information.
- Treat imported CSV files and generated model artifacts as untrusted input.
- Do not place passwords, API keys, access tokens or other secrets in source files, commits, issues or screenshots.
- Keep the browser, operating system and dependencies up to date.
- A locally processed CSV should remain on the user's device; verify this behavior before using any modified or third-party copy of the application.
- This project is not designed or approved for consequential decisions about students.

## Response

The maintainer will review reports as time and availability permit, may ask for additional information, and will work to validate and address confirmed issues. Please do not assume a report is confirmed until the maintainer has acknowledged it.
