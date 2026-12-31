# Troubleshooting

[Home](../README.md) · [Quick reference](quick-reference.md)

Start with the smallest read-only check. Avoid reinstalling services or deleting data to resolve an unexplained symptom.

| Symptom | First checks |
| --- | --- |
| Server unreachable | Power, Ethernet, Tailscale status, local console |
| DNS fails | Check resolver ownership using [Networking](../docs/04-networking.md). If you enabled the [optional Quad9 configuration](../docs/05-tailscale.md#optional-quad9-dns-on-the-server), review its rollback steps. |
| SSH denied | Owner policy, Linux username, check-mode authentication |
| Syncthing listener red | Listen address belongs to local device, not server |
| Syncthing encryption mismatch | Folder types, untrusted flags, sharing passwords; preserve data |
| Syncthing dashboard unavailable | SSH tunnel running, local port 18384, server GUI on 8384 |
| SMB port unavailable | smbd status, ss listeners, Tailscale connectivity and firewall |
| Samba binds only localhost | Virtual interface detection; see NAS chapter for verified alternative |
| Explorer or Firefox file picker freezes while the SMB server is offline | Disconnect old SMB drive mappings and use [Windows network locations](../clients/windows.md#smb-network-locations) |
| SMB password rejected | Correct Samba account and saved client credentials |
| Recycle share cannot delete | Expected read-only behavior; copy files back |
| UpSnap ping errors | Verified unprivileged ping setting and service logs |
| Moonlight host offline, stale entry or 409 | Check the host service, private host address, scoped Windows firewall and Sunshine logs; see [streaming troubleshooting](../docs/module-04-remote-streaming.md#troubleshooting) |
| Debian USB will not boot | Check the verified ISO, Rufus DD mode, USB port and firmware boot menu; see [Debian installation](../docs/02-debian-installation.md) |
| Slow transfer | CPU idle, tailscaled/smbd usage, wired link rate, disk I/O |
| High cached RAM | Check available memory and swap rather than free memory alone |

Use systemctl status SERVICE and sudo journalctl -u SERVICE -n 50 --no-pager with the actual unit name. Keep output private. Do not disable authentication, expose ports publicly, or flush firewall rules as a diagnostic shortcut.

If remote access fails after a firewall change, use the local console and the recovery procedure in [the firewall chapter](../docs/06-firewall.md). If files appear missing, stop writes and synchronization where appropriate, inspect recovery directories and use independent copies before attempting repairs.
