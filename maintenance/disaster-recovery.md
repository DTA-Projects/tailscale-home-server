# Disaster recovery

[Home](../README.md) · [Migration](hardware-migration.md)

If the server disk fails, the files you can recover depend on what you saved elsewhere. This server still has no independent automated backup. Start by identifying which copies survived.

## Accidental deletion or overwrite

Stop further changes if possible. For SMB deletions, copy the desired file from the read-only Recycle Bin into a separate recovery location. For incoming Syncthing changes, use the server GUI version restore workflow. Check the recovered content before replacing active files. Neither mechanism protects all writes or direct server deletions.

## Disk or server failure

Avoid repeated writes to a suspected failing disk. Preserve the original disk and seek appropriate recovery assistance if irreplaceable data is at risk. Rebuild Debian on separate healthy hardware using the installation chapters. Restore from an independently verified backup when available. If no backup exists, inspect surviving client copies before reconnecting synchronization; avoid propagating deletions.

## Configuration failure

Use local console access. Restore the last known good private configuration for the affected service, validate it and restart only that service as appropriate. Do not globally flush firewall rules. Keep a record of changes and verify remote access with a second session.

## Credential or device compromise

Revoke affected access in the relevant administration console, rotate credentials and review other devices and permissions. Never commit replacement credentials or raw private configuration to Git. If a secret was published, assume it was exposed even if the file is later removed.

## Recovery readiness

Keep private credentials, data backups and recovery instructions accessible independently of the home server. Periodically test restoration to a separate directory or replacement machine. The independent backup implementation and full disaster recovery test remain planned.
