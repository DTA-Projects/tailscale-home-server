# Verify installed optional modules

[Home](../README.md)

First complete [Base finish](08-base-finish.md). Run only checks for modules you actually installed; skip all others. Run this checklist after setup and again after major changes or hardware replacement. Do not proceed to destructive tests without independent copies of important data.

## Server checks

On Debian, run as the regular administrative user:

```bash
uptime
free -h
df -h /srv
systemctl --failed
systemctl is-active tailscaled nftables upsnap "syncthing@$(id -un)" smbd smartmontools power-loss-check.timer
sudo journalctl -b -p err --no-pager
sudo nft -c -f /etc/nftables.conf
sudo ss -ltnp
```

Optional services need only be active if installed. Run `sudo testparm -s` only if Samba is installed. Expect no failed units. Review errors rather than assuming every warning is fatal. Check that the Syncthing GUI is localhost-only, UpSnap uses the server Tailscale address, and Samba and Syncthing transfer ports are protected by the firewall.

## Functional checklist

| Test | Expected result |
| --- | --- |
| New owner SSH session | Non-root login works; sudo works; direct root denied |
| Traditional SSH | Disabled after alternative access is confirmed |
| SFTP round trip | Uploaded and downloaded hashes match |
| Exit node | Client internet routing works when selected |
| Wake-on-LAN | Authorized client can wake target |
| Optional Sunshine/Moonlight | Pair and stream desktop with working input/audio; repeat [streaming checkpoint](module-04-remote-streaming.md#final-checkpoint) |
| Syncthing | Create, edit and delete a disposable file across clients |
| Syncthing versions | Incoming deletion appears in server history |
| GUI tunnel | Dashboard accessible on local port 18384; Ctrl+C closes tunnel |
| SMB | Authorized Windows and Android clients can read/write Storage |
| SMB LAN isolation | TCP 445 via physical LAN IPv4 fails; Tailscale succeeds |
| Recycle | Deleted disposable file appears; copy back succeeds; deletion in recovery share denied |
| Cellular access | Android accesses NAS with Wi-Fi off and Tailscale on |
| Reboot | Verify mounts before clients reconnect. Check services and compare a saved file against its pre-reboot checksum. |
| Independent recovery | Restore outside shared folders with the server unavailable. Compare contents and required permissions. |
| Backup power | Record detection and shutdown time against measured runtime. Track manual or automatic startup separately. |
| SMART | Completed test log and health indicators reviewed |

For large transfers, use a disposable copy and verify the destination before deleting anything. The reference achieved about 6–7 MB/s with a single-core processor and 100 Mbps Ethernet.

## Reference results

The extended SMART test completed without error on December 2, 2026. Overall SMART health passed; reallocated, pending, uncorrectable and CRC error counts were zero. This is a point-in-time result, not a reliability guarantee. Core services started after reboot with no failed units or error-level boot entries.

The December 22, 2026 read-only review checked the running host. It did not repeat the client tests above.

| Check | Observed on the reference host | Still to verify |
| --- | --- | --- |
| Power | Critical battery at 0% on AC, timer active | Runtime, shutdown and recovery with a working power source |
| Storage | Both shares restricted to the owner, recovery read-only, both recycle timestamp options enabled | Retention of an old disposable file across cleanup |
| Syncthing | One send/receive folder, staggered history up to 365 days, password-protected loopback GUI, discovery, relays and NAT traversal off | Current peer health and a fresh recovery test |
| Wake service | Dedicated account, root-owned executable, listener in the Tailscale address range | Fresh wake after reboot and application update procedure |

External-user isolation, physical outage shutdown and cancellation, power restoration, independent backup restoration and a complete clean-install reproduction remain outstanding. Do not grant external exit-node access until its isolation is independently tested.
