# Architecture - alpha foundation

```text
Browser (future React UI)
        |
        | HTTPS + authenticated API (not implemented yet)
        v
FastAPI application (read-only alpha)
        | fixed allowlist, subprocess argument array
        +--> systemd (read-only is-active queries)
        +--> validated JSON configuration and read-only scanner
```

AlecsUI 1.9.7 mixed UI, business logic, and privileged operating-system commands. The 2.0
rebuild starts with a read-only service inventory and configuration tooling that does not
change the host.

Planned boundaries:
- `api/`: HTTP routes and request/response contracts.
- `services/`: business logic, no HTTP concerns.
- `privileged/` (future): separate daemon, strict typed operations, Unix socket ACLs.
- `auth/` (future): authentication, sessions, authorization, CSRF protection.
- `audit/` (future): structured security events.
- `migrations/` (future): explicit, reversible data/config migrations.
- `frontend/` (future): React + TypeScript dashboard.

Configuration API:
- `POST /api/v1/config/validate` validates the strict 2.0 model and rejects unknown fields,
  service keys, out-of-range ports, and unsupported schema versions.
- `POST /api/v1/compatibility/scan` inspects submitted JSON without writing it or executing
  commands. It recognizes only a narrow subset and requires review for unknown data.

The legacy scanner has not been checked against representative 1.9.7 configuration files.
It is a preliminary shape scanner, not a migration tool or proof of compatibility.

Inventory states:
- `active`: systemd reports the unit active.
- `inactive`: installed but stopped.
- `failed`: systemd reports failure.
- `not-installed`: systemd cannot find the unit.
- `unsupported`: host has no systemctl.
- `unknown`: query failed or returned an unrecognized state.

Process state is not an end-to-end connectivity test. Later checks will separately verify
listening sockets and protocol handshakes.
