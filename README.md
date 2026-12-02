# Home Server Documentation

A beginner-friendly, reproducible guide to building and maintaining a lightweight Debian home server using spare hardware.

The goal is to make a fresh installation or future hardware replacement possible without relying on undocumented configuration changes.

> **Work in progress:** This repository describes a working reference implementation. Installation chapters are being audited and written. It is not yet a complete rebuild guide.

## What the server provides

- Private remote connectivity and administration with Tailscale and Tailscale SSH.
- Remote internet routing using a Tailscale exit node.
- Wake-on-LAN using UpSnap.
- Centralized file synchronization with Syncthing.
- On-demand network storage using Samba, with a protected read-only recovery share.
- Alternative file transfers using SFTP.
- Automatic security updates, disk monitoring and hardware-appropriate power management.

## Architecture

```mermaid
flowchart LR
    W[Windows desktop or laptop] --> T[Private Tailscale network]
    P[Android phone] --> T
    O[Other authorized devices] --> T
    T --> H[Debian home server]
    H --> D[Syncthing: synchronized files]
    H --> S[Samba: on-demand storage]
    H --> A[SSH and UpSnap]
    S --> R[Read-only deleted-file recovery]
```

| Directory | Purpose |
| --- | --- |
| `/srv/drive` | Synchronized everyday files |
| `/srv/drive/.stversions` | Server-side Syncthing version history |
| `/srv/storage` | On-demand network storage |
| `/srv/storage/.recycle` | Samba deleted-file recovery |

The reference implementation uses a repurposed single-core laptop with approximately 2.5 GiB usable RAM and a 250 GB hard drive. These are reference specifications, not minimum requirements. More capable hardware is suitable too.

## Installation guide (planned order)

Chapters will be linked as they are completed.

| Chapter | Topic |
| --- | --- |
| 01 | Hardware selection and preparation |
| 02 | Debian installation |
| 03 | System configuration and updates |
| 04 | Networking and DNS |
| 05 | Tailscale and access policy |
| 06 | Firewall and safe rollback |
| 07 | Remote administration and SFTP |
| 08 | Wake-on-LAN |
| 09 | Power management and disk monitoring |
| 10 | Syncthing |
| 11 | Samba network storage and recovery |
| 12 | Independent backups |
| 13 | End-to-end verification |

Client setup guides will cover Windows and Android first. Additional platforms will be clearly marked as untested until verified.

## Security and recovery

No router port forwarding is required for the documented file-sharing design. Network access is restricted using Tailscale policy, a host firewall and service authentication. External-user isolation still requires independent testing; do not grant external access on the assumption that isolation has been proven.

Syncthing versions and Samba recycled files reside on the same physical disk as the active data. They are **not independent backups**. Samba recycling does not protect against every overwrite or deletion through other protocols. Independent backups are planned; retain another copy of important files.

## Project status

See the [roadmap](maintenance/roadmap.md) for verified, configured and planned work, and the [documentation standards](CONTRIBUTING.md) for privacy and reproducibility requirements.

Public examples use placeholders instead of real addresses, credentials and device identities. Never commit secrets or raw private server configuration.
