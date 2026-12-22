# Roadmap and verification status

These results cover the original server through December 16, 2026. A complete reinstall from a blank disk still needs testing.

| Component | Status | Notes |
| --- | --- | --- |
| Debian and system optimization | Verified | Running minimal Debian; automatic update configuration inspected |
| Tailscale SSH and exit node | Verified | Owner access and exit routing tested |
| Firewall | Configured | SMB physical LAN access blocked in client test; external-user isolation pending |
| UpSnap and remote desktop | Verified | Wake-on-LAN and remote desktop tested |
| Power-loss shutdown | Configured | Timer active; physical outage and cancellation tests pending |
| Syncthing | Verified | Creation, modification, deletion and server versioning tested |
| Samba storage | Verified | Windows and Android access, cellular access and file transfers tested |
| [Mod library SMB updates](../docs/portable-mod-instances.md#update-the-smb-archive-with-robocopy) | Verified | December 16 comparison passed across 20,365 files. December 22 expanded archive update completed without failures; follow-up reported three files in the Copied column. Final metadata agreement, hash verification and restore testing pending. |
| [Minecraft Java with Prism](../docs/portable-mod-instances.md#minecraft-java-with-prism-launcher) | Desktop tested | Owner reports stable Vanilla Plus gameplay. Laptop restore and world sync pending. |
| [Secondary compute host](in-progress.md#secondary-compute-host) | Setup reported | Bare-metal Debian 13.7 installed and SSH service active. Desktop login, workload hosting and remote gaming tests pending. |
| [Fallout mod instances](../docs/portable-mod-instances.md) | Desktop tested | Owner confirmed VNV, TTW and TMR desktop launches and TMR gameplay. Laptop restore pending. |
| Recycle recovery share | Verified | Recovery by copying and read-only deletion protection tested |
| NAS throughput | Verified | Observed approximately 6–7 MB/s on reference hardware |
| Service startup after reboot | Verified | Core services active; complete client reconnection checklist pending |
| Extended disk self-test | Verified | Completed without error; overall SMART passed and key sector/CRC counts zero |
| External Tailscale user isolation | Planned | Do not share access until independently tested |
| Independent versioned backups | Planned | Separate backup destination required |
| Hardware migration guide | Written | Proposed runbook; actual migration not tested |
| Additional client platforms | Planned | Do not label untested platforms verified |
| Full clean-install reproduction | Planned | Audit and test installation chapters |

## Repository safeguards

The [privacy check](../CONTRIBUTING.md#automatic-privacy-check) scans staged files locally and checks the repository before Pages publication. Each clone needs its own hook activation.

## Next milestones

- Implement independent backups when a separate destination is available, then test restoration.
- Independently verify external-user isolation before enabling sharing.
- Test physical power loss, cancellation and restoration under safe conditions.
- Reproduce the installation on fresh hardware and test the migration runbook.
- Extend platform-specific guides as new clients are tested.
