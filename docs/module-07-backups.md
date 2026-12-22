# Optional module — Independent backups (planned)

[Home](../README.md)

**Planned.** The server still needs an independent backup and a successful test restore. Keep a separate copy of important files while this work is pending.

Syncthing history and Samba recycling live on the same disk as the originals. They cannot protect against disk failure, theft or destructive administrative changes. Until an independent backup exists, retain the original copy of important files elsewhere.

## Planned design

Use a separately attached drive or independent remote destination with a versioned, encrypted backup tool such as Restic. Include /srv/drive (including its version history), /srv/storage (including its recycle bin), and selected private service configuration and state. A consistent copy of application databases may require stopping the corresponding service briefly or using a supported backup procedure.

Keep repository credentials and recovery instructions in a private password manager, not this repository. Verify the destination is actually mounted on a separate device before running any scheduled backup; do not allow a missing mount to silently fill the system disk.

## Acceptance criteria

- Backup runs automatically and records success or failure.
- Retention policy is intentional and documented.
- Repository integrity checks run periodically.
- A disposable file and a representative directory can be restored to a separate location and compared.
- Recovery works with the original server unavailable.
- At least one backup copy is protected from ordinary client deletion.

Implementation is deferred until suitable backup storage is available. See [disaster recovery](../maintenance/disaster-recovery.md).
