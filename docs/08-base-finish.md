# 08 — Base finish — your Tailscale-based home server

[Home](../README.md) · [Previous: SSH and SFTP](07-remote-access.md) · [Next: choose your modules](09-module-catalog.md)

Congratulations: once the checks below pass, your Tailscale-based Debian home server is ready for private remote administration. You do not need Syncthing, Samba, UpSnap, an exit node or streaming software to finish it.

## What the base contains

Debian, wired networking, automatic system updates, Tailscale private connectivity, a host firewall and non-root remote administration. SFTP is available through Tailscale SSH without Samba. Keep local console access for recovery.

## Final checks

On the Debian server:

```bash
sudo whoami
uptime
free -h
df -h /
systemctl --failed
systemctl is-active tailscaled nftables unattended-upgrades
sudo nft -c -f /etc/nftables.conf
sudo nft list table inet home_firewall
getent hosts debian.org
sudo journalctl -b -p err --no-pager
```

- [ ] Debian boots without the installer USB.
- [ ] Regular user can use sudo.
- [ ] Wired network, DNS and package updates work.
- [ ] Automatic updates are configured and enabled.
- [ ] Authorized client can reach the server through Tailscale.
- [ ] A new non-root Tailscale SSH connection works and sudo works within it.
- [ ] Direct root SSH is denied; conventional SSH is disabled only after alternate access is verified.
- [ ] Custom firewall is active and syntax validation succeeds.
- [ ] No unexplained failed services or critical errors remain.
- [ ] Reboot at a safe time, then repeat SSH and firewall checks.

> [!IMPORTANT]
> Do not require /srv/drive, /srv/storage, application ports or optional service units at this checkpoint. They are created only by their respective modules. If the server contains important data, keep independent backups; a base installation does not provide backups.

For an always-on laptop, confirm it will not suspend unexpectedly; see [power management](module-06-power-management.md). Disk health checks in that chapter are strongly recommended for reused hardware.

## Where to go next

You can stop here, use the server for SSH/SFTP, or select any compatible module from the [module catalog](09-module-catalog.md). Each module has its own prerequisites, configuration and verification. Install only what you need. After adding modules, use the [optional-service verification guide](module-08-verification.md).
