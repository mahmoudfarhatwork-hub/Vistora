# Security Policy

## Reporting

Do not publish secrets, private data, or a reproducible security exploit in a public issue. Use GitHub's private vulnerability reporting or contact the repository owner privately through GitHub.

## Current scope

This repository is at bootstrap/specification stage and has no production application binary. Security requirements and threat models are documented before implementation.

## Baseline requirements

- Validate imported files and enforce bounded resource use.
- Avoid loading untrusted plugins or model files with unrestricted privileges.
- Keep user media and project metadata local.
- Do not add network telemetry or remote execution.
- Record security-sensitive design decisions and tests.
