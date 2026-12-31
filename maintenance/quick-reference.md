# Quick reference — service access and everyday commands

[Home](../README.md)

Use this page for everyday connections and short checks. For detailed diagnostics, command effects and the canonical [portable mod update procedure](command-reference.md#portable-mod-installations), use the [maintenance command reference](command-reference.md). For evidence and unfinished work, consult the [roadmap](roadmap.md) and [in-progress notes](in-progress.md) instead.

This page is for day-to-day use after installation. Replace uppercase placeholders with your own values; never publish your real addresses or credentials. Run commands only on the device specified.

## Find your server address

On the Debian server:

```bash
tailscale ip -4
```

Use the returned address wherever SERVER_TAILSCALE_IP appears below. Connect the client to your authorized tailnet first; the exit node is not required for ordinary server access.

## Service addresses

| Service | Address or connection |
| --- | --- |
| UpSnap | `http://SERVER_TAILSCALE_IP:8090/` |
| Syncthing server GUI | `http://127.0.0.1:18384/` after SSH forwarding |
| Samba Storage | `\\SERVER_TAILSCALE_IP\Storage` |
| Samba Recycle Bin (read-only) | `\\SERVER_TAILSCALE_IP\Recycle Bin` |
| SSH | `ssh SERVER_USERNAME@SERVER_TAILSCALE_IP` |
| SFTP | `sftp SERVER_USERNAME@SERVER_TAILSCALE_IP` |

These are address templates, not live public links. On Windows, add the two shares as [network locations](../clients/windows.md#smb-network-locations). On Android, use SMB in Material Files with the server address, port 445 and your Samba credentials. Add shortcuts to the two shares.

### Syncthing server dashboard

The server GUI is deliberately bound to localhost. From a client terminal with an SSH client, use:

```bash
ssh -N -L 127.0.0.1:18384:127.0.0.1:8384 SERVER_USERNAME@SERVER_TAILSCALE_IP
```

Leave the terminal open and browse to http://127.0.0.1:18384/ . Press Ctrl+C in the terminal to close the tunnel. The alternate local port avoids conflicts with a client's own Syncthing dashboard. SSH forwarding depends on server policy and must be tested; do not expose the GUI publicly as a workaround. Opening the dashboard through this exact tunnel and closing it with Ctrl+C were verified on Windows.

## Remote desktop and gaming (optional)

Connect Tailscale, wake the Windows host using UpSnap if necessary, then open Moonlight and select the paired desktop. Add new hosts using DESKTOP_TAILSCALE_IP, not SERVER_TAILSCALE_IP. The Sunshine management page is `https://localhost:47990/` on the Windows host itself. See [streaming setup and troubleshooting](../docs/module-04-remote-streaming.md).

## Update the private mod library

Use the [Robocopy preview, update and verification steps](../docs/portable-mod-instances.md#update-the-smb-archive-with-robocopy) from Windows with launchers and games closed. Check for newer server saves before copying. Review server-only files individually.

## Restore a deleted NAS file

Open the read-only Recycle Bin share. Copy the desired file back into Storage, preferably under a new name if a file already exists. Do not move it: the recovery share denies deletion. This recovery workflow was tested.

## Empty the NAS recycle bin

The [scheduled cleanup](../docs/module-02-nas-storage.md#recycle-bin-retention) applies the 30-day retention policy. The manual procedure below removes all recycled items regardless of age.

Run on Debian as the storage owner. This is permanent; do not run it unless you have reviewed the contents and retained any needed files. Pause client deletions during cleanup.

```bash
ls -lah /srv/storage/.recycle
du -sh /srv/storage/.recycle
find /srv/storage/.recycle -mindepth 1 -print
```

Only after reviewing the output:

```bash
find /srv/storage/.recycle -mindepth 1 -delete
ls -lah /srv/storage/.recycle
```

The command preserves the recycle directory itself and does not touch active Storage files or Syncthing versions. No Samba restart is required. Direct SSH/SFTP deletion bypasses SMB recycling.

## Check Syncthing version history

On Debian:

```bash
ls -lah /srv/drive/.stversions
du -sh /srv/drive/.stversions
```

Use the server dashboard's folder version restoration interface to recover previous versions. The reference retention is staggered, up to 365 days, for changes received from other devices. Do not manually empty the version directory unless you understand the consequences.

## Routine health checks

On Debian:

```bash
uptime
free -h
df -h /srv
systemctl --failed
systemctl is-active tailscaled nftables upsnap syncthing@debian smbd smartmontools power-loss-check.timer
```

Replace debian in the Syncthing unit name if you installed it for another user. Check recent service errors with `sudo journalctl -b -p err --no-pager`. Use `top` for live CPU and memory usage; press q to exit.

For disk health, first identify your disk using `lsblk`, then run `sudo smartctl -a /dev/DEVICE` with the correct whole-disk device. Do not assume the reference disk name is universal.

## Additional administration commands

On Debian, use `sudo smartctl -l selftest /dev/DEVICE` to inspect completed disk tests, and `sudo smartctl -c /dev/DEVICE` for progress. Use `sudo nft list table inet home_firewall` to inspect the custom firewall without changing it. Validate Samba with `sudo testparm -s`. To restart an individual application after completing transfers, use `sudo systemctl restart upsnap`, `sudo systemctl restart smbd` or `sudo systemctl restart syncthing@SERVER_USERNAME` after substitution. For a planned reboot use `sudo reboot` only when transfers and disk tests have finished.

## Important limitations

Recovery folders are on the same disk as active files and do not replace independent backups. External-user isolation remains unverified. Never flush the firewall or disable remote access services casually. Use a local console or validated rollback plan for risky network changes.
