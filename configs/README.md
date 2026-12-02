# Configuration templates

[Home](../README.md)

These are sanitized reference examples, not an automated installer. Read the associated chapter before copying a file. Substitute all placeholders locally, verify paths and ownership, and never commit personalized copies or credentials.

| Template | Destination / instructions |
| --- | --- |
| [nftables.conf.example](nftables.conf.example) | /etc/nftables.conf — [firewall safety and validation](../docs/06-firewall.md) |
| [nftables service override](systemd/nftables.override.conf) | /etc/systemd/system/nftables.service.d/override.conf |
| [smb.conf.example](smb.conf.example) | /etc/samba/smb.conf — [NAS guide](../docs/module-02-nas-storage.md) |
| [smbd service override](systemd/smbd.override.conf) | /etc/systemd/system/smbd.service.d/override.conf |
| [tailscale-policy.json.example](tailscale-policy.json.example) | Admin policy editor — [Tailscale guide](../docs/05-tailscale.md); merge carefully, not blindly |
| [UpSnap service](systemd/upsnap.service.example) | /etc/systemd/system/upsnap.service — [UpSnap guide](../docs/module-03-wake-on-lan.md) |
| [AC loss script](../scripts/power-loss-check.sh.example) | /usr/local/sbin/power-loss-check — [hardware-specific prerequisites](../docs/module-06-power-management.md) |
| [AC loss service](systemd/power-loss-check.service) | /etc/systemd/system/power-loss-check.service |
| [AC loss timer](systemd/power-loss-check.timer) | /etc/systemd/system/power-loss-check.timer |

The scripts and templates contain no credentials. Syncthing configuration is documented through its GUI rather than exporting private XML. Use a physical console for initial firewall changes. External sharing is intentionally excluded from the policy example pending isolation testing. These files are derived from the audited reference configurations; they have not been independently deployed as a complete set on a new machine.
