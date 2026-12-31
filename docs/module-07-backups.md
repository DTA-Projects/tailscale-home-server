# Optional module — Independent backups (planned)

[Home](../README.md)

**Planned.** The automated server backup workflow and an independent restore remain unverified. Check existing backups before adding another system.

Syncthing history and Samba recycling live on the same disk as the originals. They cannot protect against disk failure, theft or destructive administrative changes. Keep an independent copy of important files. For each data set, record the newest recoverable version and the maximum acceptable loss of changes. A separate copy of an original may omit later edits, version history and service state.

## Planned design

Use a separately attached drive or independent remote destination with a versioned, encrypted backup tool such as Restic. Include /srv/drive (including its version history), /srv/storage (including its recycle bin), and selected private service configuration and state. A consistent copy of application databases may require stopping the corresponding service briefly or using a supported backup procedure.

Keep repository credentials and recovery instructions in a private password manager, not this repository. Verify the destination is actually mounted on a separate device before running any scheduled backup; do not allow a missing mount to silently fill the system disk.

## Acceptance criteria

- Alert on failed, incomplete and missed jobs. Compare the age of the newest complete recovery point with the agreed limit. A [Restic backup exit code of 3](https://restic.readthedocs.io/en/stable/040_backup.html) means the snapshot is incomplete.
- Retention policy is intentional and documented.
- Schedule [repository checks](https://restic.readthedocs.io/en/stable/045_working_with_repos.html). Plain `restic check` skips reading all pack contents. Schedule `restic check --read-data` when feasible or rotate numbered subsets with `--read-data-subset=n/t` and record coverage.
- A disposable file and a representative directory can be restored to a separate location and compared.
- Recovery works with the original server unavailable.
- At least one backup copy is protected from ordinary client deletion.

Test existing copies now. Add storage if coverage, independence or capacity falls short. See [disaster recovery](../maintenance/disaster-recovery.md).
