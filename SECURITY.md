# Security Policy

This repository contains a skill document and a Python gate script.
It has no runtime service and handles no user data.

## Reporting

If you find a secret, credential, or personal data committed to
this repository, or a way the gate script can be bypassed to hide
one, please report it privately through the maintainer's GitHub
profile rather than opening a public issue with the value included.
Never paste a real secret into an issue.

## Scope

- Supported version: the latest release on `main`.
- The gate script `scripts/cek-struktur.py` is a consistency and
  secret-shape check, not a security boundary. CI running it is not
  integrity proof against someone who can change both the script
  and the content; branch protection is the owner's GitHub setting.
