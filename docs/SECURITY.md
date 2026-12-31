# Security

- This release contains no credentials, `.env` values, tokens, webhook URLs, or secret files.
- No old project `.git` history is included; the public repository history starts with the sanitized release.
- Excluding credentials does not revoke them. If you believe a credential was exposed, rotate it.
- Report security issues privately to the release owner through GitHub.
- `verify.py` is a manifest/format/secret/PII pattern check, not a security audit.
