# Roadmap and verification status

The December 22, 2026 audit checked the running Toshiba without changing it. Earlier client tests are identified below. The [remediation plan](remediation.md) explains what remains open and how to verify each change.

## December 22 host baseline

- Debian 13 with no failed units or error-level entries reported this boot. Debian updates can request a 04:30 restart even with users connected. The last upgrade service run succeeded. Zero upgrades were listed against cached metadata.
- All three expected Quad9 resolvers were present. Time was synchronized. Tailscale SSH was enabled and conventional SSH was disabled. Both exit routes were advertised with live and persistent forwarding settings. No extra subnet routes were advertised.
- The custom input and forward chains defaulted to drop. The host accepted tailnet input. Effective access still depends on the central policy. The firewall syntax check and scoped stop override passed inspection.
- The Fast Ethernet link ran at 100 Mbps full duplex. The root filesystem used 23% of its space. Syncthing history and Samba recovery share the originals’ disk. Neither survives loss of that disk.

## Verification history

| Component | Status | Notes |
| --- | --- | --- |
| Debian and system optimization | Verified | Running minimal Debian; automatic update configuration inspected |
| Tailscale SSH and exit node | Verified | Earlier owner access and exit routing tests passed |
| Firewall | Configured | SMB physical LAN access blocked in client test; external-user isolation pending |
| UpSnap and remote desktop | Verified | Wake-on-LAN and remote desktop tested |
| Power-loss shutdown | Configured | Timer active, battery critical at 0%. Assume no runtime and leave AC connected |
| Syncthing | Verified | Creation, modification, deletion and server versioning tested |
| Samba storage | Verified | Windows and Android access, cellular access and file transfers tested |
| [Mod library SMB updates](../docs/portable-mod-instances.md#update-the-smb-archive-with-robocopy) | Verified | December 16 comparison passed across 20,365 files. December 22 expanded archive update completed without failures; follow-up reported three files in the Copied column. Final metadata agreement, hash verification and restore testing pending. |
| [Minecraft Java with Prism](../docs/portable-mod-instances.md#minecraft-java-with-prism-launcher) | Desktop tested | Owner reports stable Vanilla Plus gameplay. Laptop restore and world sync pending. |
| [Secondary compute host](in-progress.md#secondary-compute-host) | Setup reported | Bare-metal Debian 13.7 installed and SSH service active. Desktop login, private media storage and workload tests pending. |
| [Fallout mod instances](../docs/portable-mod-instances.md) | Desktop tested | Owner confirmed VNV, TTW and TMR desktop launches and TMR gameplay. Laptop restore pending. |
| Recycle recovery share | Verified | Recovery by copying and read-only deletion protection tested |
| NAS throughput | Verified | Observed approximately 6–7 MB/s on reference hardware |
| Service startup after reboot | Verified | Core services active; complete client reconnection checklist pending |
| Extended disk self-test | Verified | Completed without error; overall SMART passed and key sector/CRC counts zero |
| External Tailscale user isolation | Planned | Do not share access until independently tested |
| Independent versioned backups | Planned | Verify coverage and restoration of existing copies before choosing storage |
| Hardware migration guide | Written | Proposed runbook; actual migration not tested |
| Additional client platforms | Planned | Do not label untested platforms verified |
| Full clean-install reproduction | Planned | Audit and test installation chapters |

## Repository safeguards

The [privacy check](../CONTRIBUTING.md#automatic-privacy-check) scans staged files locally and checks the repository before Pages publication. Each clone needs its own hook activation.

## Next milestones

- Test an independent restore now where copies exist. Automate uncovered backups and monitor their freshness.
- Independently verify external-user isolation before enabling sharing.
- Confirm independent recovery and sufficient backup runtime before a controlled power test.
- Reproduce the installation on fresh hardware and test the migration runbook.
- Extend platform-specific guides as new clients are tested.
