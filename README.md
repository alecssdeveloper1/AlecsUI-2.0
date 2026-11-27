# AlecsUI 2.0

AlecsUI 2.0 is an early rebuild of the AlecsUI server management platform. This repository
currently contains a read-only FastAPI backend foundation. It does not install packages,
change firewall rules, create users, restart services, or modify a server.

## Current scope

- FastAPI health endpoint and read-only inventory of a fixed systemd service allowlist.
- Strict configuration schema and validation endpoint.
- Preliminary, read-only scanner for a subset of AlecsUI 1.9.7 JSON configuration.
- No shell command construction and no arbitrary command endpoint.
- Automated tests for health, inventory, configuration validation, and scanning.
- API binds to `127.0.0.1` by default.

## Requirements

- Python 3.11+
- Linux with systemd for real service-state discovery (development can run elsewhere).

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn alecsui.main:app --host 127.0.0.1 --port 8765 --reload
```

Open `/health`, `/api/v1/services`, and `/docs` on `127.0.0.1:8765`.
Configuration validation is available at `POST /api/v1/config/validate`; the preliminary
compatibility scan is at `POST /api/v1/compatibility/scan`.

Example configuration body:

```json
{
  "schema_version": "2.0",
  "services": {
    "ssh": {"enabled": true, "port": 2222, "protocol": "TCP"}
  }
}
```

The compatibility scanner recognizes only a conservative subset. The AlecsUI 1.9.7 source
configuration schema has not yet been provided, so its report is preliminary, never imports
settings, and marks unknown values for review. Do not use it as a migration tool.

## Security boundary

This alpha is for local development and isolated test VMs only. Do not expose it publicly.
Authentication, authorization, CSRF protections, secure sessions, audit logging, and a separate
privileged daemon are required before remote administration is implemented.

## Principles

1. Read-only first; mutations only after policy and tests exist.
2. Never run shell commands with `shell=True`.
3. Never accept arbitrary systemd unit names from HTTP requests.
4. Never delete or overwrite unknown server files.
5. Production systems are not development environments.

## Project status

See [the roadmap](docs/ROADMAP.md) and [the architecture notes](docs/ARCHITECTURE.md).
This is alpha software and is not ready for production or public network exposure. A license
has not yet been selected; ask the project owner before reusing or redistributing this code.
