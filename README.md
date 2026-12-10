# Webhook HMAC Signature Verification Workbench

**GOVIND AI LABS — Govind Singh Kushwah**

Verify fictional webhook payload signatures using HMAC-SHA256 and constant-time digest comparison.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Synthetic hex-encoded key and payload only. Never place real secrets in JSON or Git. No endpoint, replay protection, timestamp verification or key management. Use synthetic data only.

## Research Context and Attribution

- [n8n-io/n8n](https://github.com/n8n-io/n8n) — register #58, reported license: NOASSERTION; research reference only.
- [HigherGov/API](https://github.com/HigherGov/API) — register #134, reported license: unknown; research reference only.
- [RFC 4231](https://www.rfc-editor.org/rfc/rfc4231), section 4.2: public HMAC-SHA256 known-answer test vector.

Independently written with AI assistance. No upstream repository code, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
