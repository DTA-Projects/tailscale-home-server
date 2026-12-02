# Hardware replacement and migration

[Home](../README.md)

This is a proposed migration runbook, not a tested end-to-end migration. Preserve the old server until the replacement is verified. A public configuration guide is not a backup of private state.

## Before replacing hardware

1. Inventory services, package versions, storage paths, network interfaces, account ownership and boot mode privately.
2. Obtain independent, verified copies of all important data. Do not migrate the only copy.
3. Record private service state locations: Syncthing configuration, certificate/key and database; UpSnap data; Samba credential information or a plan to recreate passwords; custom systemd files and firewall configuration. Keep these encrypted and out of Git.
4. Record client mappings, folder IDs and the old server's private address. Plan downtime and stop client writes during the final copy.

## Build the replacement

Follow the base installation through [Base Finish](../docs/08-base-finish.md), then reinstall only your selected [optional modules](../docs/09-module-catalog.md) on the new hardware. Adapt architecture, interface names, disk names, firmware and power handling. Register the new server in Tailscale; expect its address to differ. Do not assume copying an old Tailscale identity is supported or necessary. Adjust private access policy as needed.

Create the same storage paths and verify ownership. Restore data including hidden recovery directories, with an integrity check. Use a private transfer or backup restore, not a public repository.

## Migrate services

- **Syncthing:** choose either a supported identity-preserving migration or pair the new server as a new device. For identity preservation stop the old service before copying its private state and never run both with the same identity. Check version compatibility, folder paths and IDs before starting. For new identity, pause clients, pair with the new hub and verify existing data before allowing writes or removing the old device.
- **Samba:** restore the sanitized share settings and recreate credentials privately or use a supported private credential migration. Preserve .recycle and its permissions.
- **UpSnap:** migrate its private data using a consistent stopped-service copy where compatible. Update its bind address and verify target details.
- **Firewall:** adapt the wired interface and validate from a local console; do not copy a full live ruleset.
- **Power:** identify the new hardware's power devices; do not enable laptop-specific shutdown on an incompatible machine.

## Cutover

Update Windows mappings, Android SMB connection, Syncthing remote addresses, SSH bookmarks and dashboard links. Run the full [verification checklist](../docs/module-08-verification.md). Compare file counts and hashes for important data. Verify recovery and backups before decommissioning the old server. If verification fails, stop the replacement's writes and return clients to the preserved old server; reconcile any changes made since cutover before resuming.
