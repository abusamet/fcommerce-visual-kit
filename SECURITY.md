# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 0.1.x | ✅ |

## Reporting a vulnerability

Please report security issues privately through GitHub's
[private vulnerability reporting](https://github.com/abusamet/fcommerce-visual-kit/security/advisories/new)
for this repository instead of opening a public issue.

## Scope notes

fcommerce-visual-kit runs fully offline with no API keys and no network
calls. It treats the product brief as untrusted text: poster output is
XML-escaped, and brief validation rejects malformed input with clear errors.
Reports about escaping bypasses or unsafe file writing in the CLI are in
scope.
