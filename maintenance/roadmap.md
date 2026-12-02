# Roadmap and verification status

Status of the reference implementation as of December 1, 2026. This records observed results, not a guarantee that a fresh installation has been independently reproduced.

| Component | Status | Notes |
| --- | --- | --- |
| Debian and system optimization | Verified | Running minimal Debian; automatic update configuration inspected |
| Tailscale SSH and exit node | Verified | Owner access and exit routing tested |
| Firewall | Configured | SMB physical LAN access blocked in client test; external-user isolation pending |
| UpSnap and remote desktop | Verified | Wake-on-LAN and remote desktop tested |
| Power-loss shutdown | Configured | Timer active; physical outage and cancellation tests pending |
| Syncthing | Verified | Creation, modification, deletion and server versioning tested |
| Samba storage | Verified | Windows and Android access, cellular access and file transfers tested |
| Recycle recovery share | Verified | Recovery by copying and read-only deletion protection tested |
| NAS throughput | Verified | Observed approximately 6–7 MB/s on reference hardware |
| Service startup after reboot | Verified | Core services active; complete client reconnection checklist pending |
| Extended disk self-test | In progress | Final result not yet recorded |
| External Tailscale user isolation | Planned | Do not share access until independently tested |
| Independent versioned backups | Planned | Separate backup destination required |
| Hardware migration guide | Planned | Include data, identity and configuration recovery |
| Additional client platforms | Planned | Do not label untested platforms verified |
| Full clean-install reproduction | Planned | Audit and test installation chapters |

## Next documentation milestones

- Audit actual system and service configurations locally.
- Write hardware preparation and Debian installation chapters.
- Document networking, firewall and remote access in safe dependency order.
- Document Syncthing, Samba and client onboarding.
- Add maintenance, recovery and hardware replacement procedures.
- Review all examples for sensitive information before publication.
