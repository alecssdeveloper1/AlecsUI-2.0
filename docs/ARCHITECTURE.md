# AlecsUI 2.0 architecture

## Runtime carried forward from 1.9.7

The installation entry point is the root `install.sh`. It installs the shell menu, web panel,
protocol services, and systemd units. The web panel and helper are embedded in the installer
source and extracted during installation. The installer includes backup, upgrade, and
manifest-based uninstall paths.

```text
Administrator shell
        |
        v
install.sh / menu
        |
        +--> protocol services (SSH, Xray, OpenVPN, Hysteria2, WireGuard, DNS tunnel)
        +--> AlecsUI panel (HTTP API + web UI)
        +--> allowlisted privileged helper over a Unix socket
```

The root `alecsui/` Python package is a separate read-only API prototype from the first alpha.
The production installer does not install or start it. It remains outside the runtime path
until a future migration integrates and tests it.

## Safety boundaries

- The installer takes backups before upgrade and uninstall operations.
- Service and file changes are intended to target AlecsUI-owned resources only.
- The privileged helper exposes a fixed operation and service allowlist.
- Foreign services and unknown files must remain untouched.
- Production release requires the staging VM matrix in `docs/ROADMAP.md`.

## Legal and branding

AlecsUI and Alecs are the product and maintainer branding. The existing GPL-3.0 license and
required upstream notices are retained in `LICENSE` and `NOTICE` because this runtime derives
from the AlecsUI 1.x codebase.
