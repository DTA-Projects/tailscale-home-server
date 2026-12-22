# Maintenance command reference

[Home](../README.md) · [Service addresses](quick-reference.md) · [Troubleshooting](troubleshooting.md)

Run server commands in a Debian terminal or SSH session. Use PowerShell on Windows for archive updates. Replace placeholders before running commands. Keep raw logs, addresses and account details private.

## Portable mod installations

Use this one-way update when adding a modlist or changing an existing portable installation. Close games, MO2, Prism and Wabbajack. Check the [private SMB share](../docs/module-02-nas-storage.md) in Explorer and confirm that the local saves and profiles are the versions you want to keep. A copy can overwrite newer server files.

Replace `ServerIP` with the server's Tailscale IP or hostname. Adjust `Z:\Modding` and the share name if needed. Everything under the source is in scope, including downloads, saves and any Wabbajack installer folder. Check for credentials or unrelated files first. Files outside the folder, such as manually installed game files, need separate recovery steps.

**Preview in Windows PowerShell** with `/L`. Check the source and destination at the top of the output. Stop if they are reversed or an existing archive unexpectedly needs a full copy.

```powershell
robocopy "Z:\Modding" "\\ServerIP\Storage\Modding" /E /Z /XJ /R:2 /W:5 /XF *.log /L
```

**Update the archive** using the same paths.

```powershell
robocopy "Z:\Modding" "\\ServerIP\Storage\Modding" /E /Z /XJ /R:2 /W:5 /XF *.log
```

| Switch | Effect |
| --- | --- |
| `/E` | Include subdirectories, even empty ones. |
| `/Z` | Allow interrupted file copies to resume when rerun. |
| `/XJ` | Skip junction points. |
| `/R:2 /W:5` | Retry failed copies twice, waiting five seconds between attempts. |
| `/XF *.log` | Exclude log files throughout the tree. |

**Verify** by checking `$LASTEXITCODE` immediately after the copy. A value of 8 or higher indicates a failure. Review mismatches and extras even for lower codes. Repeat the preview. Expect zero pending file copies, mismatches and failures for an unchanged source. Robocopy skips matching files by metadata. This check does not compare file contents byte for byte.

Server-only files remain, including old names after renames. Avoid `/MIR` and `/PURGE` for this workflow. Keep a dated copy or [independent backup](../docs/module-07-backups.md) for recovery of overwritten files. See [portable mod instances](../docs/portable-mod-instances.md#update-the-smb-archive-with-robocopy) for the four-thread alternative and restore tests.

## Quick health check

Run on Debian. Skip the last two checks if their services are absent.

```bash
uptime
free -h
df -h
systemctl --failed
systemctl list-timers --all
sudo journalctl -p err -b -n 20 --no-pager
tailscale status
systemctl is-active smbd
```

Check for unexpected reboots, low available memory or disk space, failed units and recent errors. Confirm expected timers have a next run and Samba reports `active`.

## Tailscale and network

The first five commands work on either client or server. Replace `SERVER` with a peer's Tailscale name or IP. The remaining commands run on Debian.

| Command | What to check |
| --- | --- |
| `tailscale status` | Look for direct or relayed connections during traffic. |
| `tailscale ping SERVER` | Check peer reachability and latency. A direct path can still be slow. |
| `tailscale netcheck` | Inspect local UDP connectivity and relay latency. |
| `tailscale ip -4` | Find this device's Tailscale IPv4 address. |
| `tailscale version` | Identify the installed client version. |
| `ip -br addr` and `ip route` | Identify interfaces and routes. |
| `ip -s link` | Check for increasing errors or dropped packets. |
| `sudo ethtool INTERFACE` | Check negotiated Ethernet speed and duplex. |
| `getent hosts example.com` | Test name resolution. |
| `sar -n DEV 1` | Watch throughput per interface. Stop with Ctrl+C. |
| `sudo iftop -i INTERFACE` | Watch bandwidth by connection. Press q to exit. |

## Samba and Windows clients

| Where | Command | Purpose |
| --- | --- | --- |
| Windows PowerShell | `Get-SmbConnection` | Check connected servers and shares. |
| Windows PowerShell | `Get-SmbMapping` | Inspect mapped shares. |
| Windows PowerShell | `Get-NetAdapter` | Check adapter state and link speed. |
| Windows PowerShell | `Test-NetConnection SERVER -Port 445` | Check TCP reachability. Share permissions still need a separate test. |
| Debian | `sudo smbstatus` | Check current Samba sessions. |
| Debian | `sudo smbstatus -S` | List connected shares. |
| Debian | `sudo smbstatus -L` | Inspect file locks before maintenance. |
| Debian | `sudo testparm -s` | Validate and display the Samba configuration. |

## CPU and storage

| Command | Purpose |
| --- | --- |
| `hostnamectl`, `uname -r`, `lscpu` | Identify the OS, kernel and CPU. |
| `top` or `htop` | Inspect active processes. Press q to exit. |
| `last reboot`, `sensors` | Check reboot history and available temperature sensors. |
| `df -ih`, `lsblk -f`, `findmnt` | Check free inodes, identify disks and confirm mount points. |
| `sudo du -h --max-depth=1 /path` | Find large directories under a chosen path. Can generate heavy disk traffic. |
| `iostat -xz -y 1 10` | Sample ten seconds of live disk activity, skipping the since-boot report. |
| `sudo iotop` | Identify processes doing disk I/O. |
| `sudo smartctl -a /dev/DEVICE` | Read drive health after identifying the whole disk with `lsblk`. |
| `sudo smartctl -l selftest /dev/DEVICE` | Inspect previous self-tests. |
| `sudo journalctl -k -b -p warning` | Look for kernel warnings and storage errors this boot. |

For slow copies, compare `wkB/s` (write throughput), `w_await` (average write delay in milliseconds), `f/s` (flushes per second), `aqu-sz` (queue length) and `%util` (device busy time). High CPU `%iowait` alone cannot identify a failing disk. Compare several intervals during a large file and a batch of small files.

## Services, firewall and access

Replace `SERVICE` with an installed unit such as `tailscaled`, `smbd`, `upsnap` or `syncthing@SERVER_USERNAME`. Substitute the actual service account.

| Command | Purpose |
| --- | --- |
| `systemctl status SERVICE` | Inspect current state and recent messages. |
| `systemctl is-enabled SERVICE` | Check startup configuration. |
| `systemctl list-units --type=service --state=running` | List running services. |
| `sudo journalctl -u SERVICE -n 50` | Read recent logs. Replace `-n 50` with `-f` to follow live until Ctrl+C. |
| `sudo nft list ruleset` | Inspect active firewall rules. |
| `sudo nft -c -f /etc/nftables.conf` | Validate the saved rules without applying them. |
| `sudo ss -tulpn` | Review listening sockets and owning processes. |
| `who`, `last -a`, `sudo lastb` | Review current, historical and failed logins where available. |
| `sudo journalctl -u ssh -n 50` | Inspect OpenSSH logs. Use `tailscaled` for Tailscale SSH diagnostics. |

## Planned maintenance

Wait for transfers and disk tests to finish. Confirm backups and a way back into the server before changing packages or restarting services. Run only the action you intend.

| Command | Effect |
| --- | --- |
| `sudo apt update` | Refresh package lists. |
| `apt list --upgradable` | Inspect available upgrades. |
| `sudo apt upgrade` | Review proposed changes before confirming installation. |
| `sudo apt autoremove --dry-run` | Preview unused package removals. |
| `sudo unattended-upgrade --dry-run` | Simulate automatic updates. |
| `sudo journalctl --disk-usage` | Check journal storage. |
| `sudo apt clean` | Remove cached package downloads. |
| `sudo systemctl restart SERVICE` | Interrupt and restart one service. Recheck its status and client access. |
| `sudo reboot` or `sudo poweroff` | Restart or shut down the server. Confirm you can power it back on remotely or locally. |

Optional tools include `sysstat` for iostat and sar, `smartmontools` for smartctl and `lm-sensors` for sensors. Install only the tools you need. See [routine maintenance](routine-maintenance.md) and [disaster recovery](disaster-recovery.md).
