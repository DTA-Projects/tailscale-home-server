# Home Server Documentation

A beginner-friendly, reproducible guide to building and maintaining a lightweight Debian home server using spare hardware.

The goal is to make a fresh installation or future hardware replacement possible without relying on undocumented configuration changes.

> **Documentation baseline:** The core installation and maintenance guides are available. The reference server has passed core functional and disk tests; a full clean-install reproduction, independent backups and several isolation and power tests remain outstanding.

**[Everyday commands and service access](maintenance/quick-reference.md)** · **[Hardware migration](maintenance/hardware-migration.md)** · **[Troubleshooting](maintenance/troubleshooting.md)**

## Start here

Read the guide in order if this is your first installation. Each chapter builds on the previous one; do not skip security prerequisites or checkpoints. Optional modules can be added after the core setup. Commands identify the device on which they should run. Replace uppercase placeholders before use. GitHub callouts highlight important settings and destructive operations.

You will need a spare server, a Windows preparation computer (for the Rufus walkthrough), a USB drive, wired networking, local console access and a separate copy of any existing important data. Start with [hardware preparation](docs/01-hardware.md), then follow the [Debian and Rufus walkthrough](docs/02-debian-installation.md).

## What the server provides

- Private remote connectivity and administration with Tailscale and Tailscale SSH.
- Remote internet routing using a Tailscale exit node.
- Wake-on-LAN using UpSnap.
- Optional remote desktop and game streaming with Sunshine and Moonlight over Tailscale.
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
    A -->|Wake-on-LAN| G[Windows gaming desktop / Sunshine]
    T <-->|Moonlight streaming| G
    S --> R[Read-only deleted-file recovery]
```

| Directory | Purpose |
| --- | --- |
| `/srv/drive` | Synchronized everyday files |
| `/srv/drive/.stversions` | Server-side Syncthing version history |
| `/srv/storage` | On-demand network storage |
| `/srv/storage/.recycle` | Samba deleted-file recovery |

The reference implementation uses a repurposed single-core laptop with approximately 2.5 GiB usable RAM and a 250 GB hard drive. These are reference specifications, not minimum requirements. More capable hardware is suitable too.

## Installation guide

Follow chapters 01–11 in order, skipping optional hardware-specific features where appropriate. Chapter 12 is a backup plan, not an implemented solution. Finish with chapter 13.

| Chapter | Topic |
| --- | --- |
| 01 | [Hardware selection and preparation](docs/01-hardware.md) |
| 02 | [Debian installation](docs/02-debian-installation.md) |
| 03 | [System configuration and updates](docs/03-system-optimization.md) |
| 04 | [Networking and DNS](docs/04-networking.md) |
| 05 | [Tailscale and access policy](docs/05-tailscale.md) |
| 06 | [Firewall and safe rollback](docs/06-firewall.md) |
| 07 | [Remote administration and SFTP](docs/07-remote-access.md) |
| 08 | [Wake-on-LAN](docs/08-wake-on-lan.md) |
| 09 | [Power management and disk monitoring](docs/09-power-management.md) |
| 10 | [Syncthing](docs/10-syncthing.md) |
| 11 | [Samba network storage and recovery](docs/11-nas-storage.md) |
| 12 | [Independent backups](docs/12-backups.md) (planned) |
| 13 | [End-to-end verification](docs/13-verification.md) |

## Optional modules

- [Sunshine and Moonlight — remote desktop and game streaming](docs/14-remote-streaming.md): Windows host setup, client pairing, streaming settings and UpSnap integration. This module does not require installing Sunshine on Debian.

## Client setup

- [Windows](clients/windows.md)
- [Android](clients/android.md)

Other platforms have not been independently tested.

## Maintenance and recovery

- [Quick reference](maintenance/quick-reference.md)
- [Routine maintenance](maintenance/routine-maintenance.md)
- [Troubleshooting](maintenance/troubleshooting.md)
- [Hardware migration](maintenance/hardware-migration.md)
- [Disaster recovery](maintenance/disaster-recovery.md)
- [Configuration templates](configs/README.md)
- [Project roadmap](maintenance/roadmap.md)

## Security and recovery

No router port forwarding is required for the documented file-sharing design. Network access is restricted using Tailscale policy, a host firewall and service authentication. External-user isolation still requires independent testing; do not grant external access on the assumption that isolation has been proven.

Syncthing versions and Samba recycled files reside on the same physical disk as the active data. They are **not independent backups**. Samba recycling does not protect against every overwrite or deletion through other protocols. Independent backups are planned; retain another copy of important files.

## Project status

See the [roadmap](maintenance/roadmap.md) for verified, configured and planned work, and the [documentation standards](CONTRIBUTING.md) for privacy and reproducibility requirements.

The guide's step-by-step organization is inspired by [Viva New Vegas](https://vivanewvegas.moddinglinked.com/intro.html): explicit prerequisites, sequential instructions, optional modules and verification checkpoints. This project is independent and does not reproduce that guide's content or branding.

Public examples use placeholders instead of real addresses, credentials and device identities. Never commit secrets or raw private server configuration.
