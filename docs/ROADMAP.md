# AlecsUI 2.0 delivery roadmap

## Completed

- Reused the AlecsUI 1.9.7 installer and panel as the feature baseline.
- Updated installer version strings and repository/update URLs for AlecsUI 2.0.
- Kept GPL-3.0 and upstream notices in `LICENSE` and `NOTICE`.
- Added local static checks and CI for the shell installer and embedded Python panel.

## Required before production release

- [ ] Run a clean install on Ubuntu 22.04 and Ubuntu 24.04 staging VMs.
- [ ] Run a clean install on Debian 12 staging VM.
- [ ] Upgrade from AlecsUI 1.9.7 with existing users, settings, certificates, and protocol state.
- [ ] Confirm backup creation and restore on each supported upgrade path.
- [ ] Run the health check and validate listener sockets for each installed protocol.
- [ ] Verify an unrelated service on a conflicting port remains untouched.
- [ ] Verify uninstall restores captured SSH/stunnel configuration and leaves foreign services intact.
- [ ] Review security report, installer diffs, checksums, and release notes.
- [ ] Publish a versioned release only after all required VM checks pass.

Until these checks pass, AlecsUI 2.0 is a staging candidate. Do not install it on a production VPS.
