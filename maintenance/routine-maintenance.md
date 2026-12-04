# Routine maintenance

[Home](../README.md) · [Commands](quick-reference.md)

## Regular checks

Check available disk space, failed units, Tailscale connectivity and synchronization status. Review automatic upgrade logs and unexpected reboots. The reference allows maintenance reboots at 04:30 local time when required, even with connected users.

```bash
df -h /srv
systemctl --failed
sudo journalctl -b -p err --no-pager
sudo du -sh /srv/drive/.stversions /srv/storage/.recycle
```

The reference Samba recycle bin has 30-day retention with daily cleanup. Review the [timer and service log](../docs/module-02-nas-storage.md#recycle-bin-retention) during routine maintenance and restore needed files before they expire. Syncthing staggered retention is up to 365 days; it does not archive changes made directly on the server.

## Periodic disk checks

Identify the actual whole disk using lsblk. Inspect SMART health and self-test history. Schedule extended tests when transfers and reboots are unlikely. Compare sector and CRC counters over time; investigate increases rather than relying solely on overall PASSED. Monitor temperatures and ensure ventilation.

## Upgrades

Review package updates before installing manually. Preserve private service configuration and data before application upgrades. UpSnap is a native release binary and needs a deliberate update process; verify the new binary and retain a rollback copy. Tailscale automatic updates are enabled on the reference. Verify services and client connections after upgrades.

Do not flush or casually restart nftables. Follow the firewall chapter for controlled changes. Never publish private logs or configuration databases.

Independent backups are not yet configured. Keep another copy of important files.
