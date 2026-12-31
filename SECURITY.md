# Security Policy

## Supported versions

Security fixes are released for the latest minor release of djangocms-rest.
Please upgrade to the most recent version before reporting an issue.

## Reporting a vulnerability

**Please do not report security issues in public** — not in GitHub issues,
pull requests, discussions, or on Discord.

Instead, send an email to **security@django-cms.org**. This is the security
contact of the django CMS Association for django CMS and all packages in the
[django-cms](https://github.com/django-cms) organization.

To help us triage the report quickly, please include:

- the affected version(s) of djangocms-rest, django CMS, Django and Python,
- a description of the issue and its impact,
- steps to reproduce, ideally a minimal proof of concept,
- any relevant configuration (e.g., `CMS_PERMISSION`, versioning, authentication classes),
- a suggested fix, if you have one,
- whether and how you would like to be credited.

## What to expect

- We will acknowledge your report and keep you informed while we investigate.
- If the issue is confirmed, we will prepare a fix privately, publish a patched
  release, and issue a security advisory (requesting a CVE where appropriate).
- We will credit you in the advisory unless you prefer to remain anonymous.
- Please give us reasonable time to release a fix before disclosing the issue
  publicly.

## Scope

djangocms-rest exposes django CMS content through a read-only API. Issues in
django CMS itself should be reported through the same address; issues in
third-party plugins or in a project's own configuration should be reported to
the respective maintainers.
