# Security

- No `.git` history is shipped. The FinAgent project's old history reportedly contained API keys; do not clone, push, or format-patch that history.
- No `.env` values are included. Credentials, beta invite files, tokens, webhook URLs, and secret files are excluded.
- Excluding credentials does not revoke them. The release owner must rotate/revoke old keys before any public push; this package does not claim that happened.
- Report security issues privately to the release owner. Do not upload the staging tree anywhere without explicit authorization.
