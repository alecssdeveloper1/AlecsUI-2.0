# AlecsUI 2.0.0 release checklist

This checklist is for isolated staging VMs. Do not run installer scenarios on production.

## Automated checks

- [x] `bash -n install.sh`
- [x] `python3 tests/extract_and_check.py`
- [x] `bash tests/installer_static_checks.sh`
- [x] GitHub Actions green for the staging-candidate commit
- [x] Review the installer diff against AlecsUI 1.9.7 (version, repository URL, maintainer branding, staging guard, panel self-test, and validated port override added).
- [x] Regenerate and verify `install.sh.sha256`

## Staging matrix

- [ ] Ubuntu 22.04: fresh install, Server check, protocol smoke tests.
- [ ] Ubuntu 24.04: fresh install, Server check, protocol smoke tests.
- [ ] Debian 12: fresh install, Server check, protocol smoke tests.
- [ ] AlecsUI 1.9.7 upgrade: users, settings, certificates, and protocol configuration retained.
- [ ] Installer reports a successful local HTTPS response for the panel and names the provider TCP port.
- [ ] Custom `PANEL_PORT` works on a fresh install and an upgrade when it is free and allowed by the provider.
- [ ] Backup restore: restored data is usable and secrets retain restrictive permissions.
- [ ] Foreign stunnel or other service on a conflicting port remains active and unchanged.
- [ ] Uninstall: AlecsUI resources removed; foreign services and original SSH config restored.
- [ ] Reinstall after uninstall succeeds.

## Maintainer release actions

- [ ] Review all staging logs and attach sanitized test evidence.
- [ ] Confirm no secrets, tokens, or live server data are in the repository.
- [ ] Approve the version tag and GitHub release assets.
- [ ] Publish `install.sh` and the matching checksum only after all required checks pass.

No stable release is approved while any required staging item remains unchecked.
