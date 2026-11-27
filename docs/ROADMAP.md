# AlecsUI 2.0 roadmap

- [x] Alpha 1: repository foundation and read-only service inventory.
- [x] Alpha 2: configuration model, validation, and preliminary compatibility report.
- [ ] Alpha 3: structured audit log and diagnostic report.
- [ ] Alpha 4: authentication, sessions, RBAC, CSRF, rate limits.
- [ ] Alpha 5: privileged daemon with typed allowlisted operations.
- [ ] Alpha 6: backup/restore with integrity verification and restore tests.
- [ ] Alpha 7: protocol adapters and user lifecycle.
- [ ] Alpha 8: React + TypeScript dashboard.
- [ ] Alpha 9: migration/upgrade engine with dry-run and rollback.
- [ ] Beta: clean-VM matrix, security tests, documentation, release process.

Production changes are out of scope until all migration and rollback acceptance tests pass.

Alpha 2 compatibility scanning is intentionally preliminary. Obtain representative AlecsUI
1.9.7 configuration samples and document their schema before expanding compatibility claims.
