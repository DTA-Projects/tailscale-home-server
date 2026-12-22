# Tailscale-Based Home Server

**[Read the documentation website →](https://dta-projects.github.io/tailscale-home-server/)**

**Build a private, modular home server with Debian and Tailscale — without exposing application services to the public internet or configuring router port forwarding.**

A beginner-friendly, step-by-step guide to turning spare hardware into a remotely accessible home server. Start with [Debian and Tailscale](#base-installation), then add [Syncthing file synchronization](docs/module-01-syncthing.md), [Samba NAS storage](docs/module-02-nas-storage.md), [Wake-on-LAN with UpSnap](docs/module-03-wake-on-lan.md), or a [Tailscale exit node](docs/module-05-exit-node.md) as needed.

The goal is to make a fresh installation or future hardware replacement possible without relying on undocumented configuration changes.

> **Documentation baseline:** The core installation and maintenance guides are available. The reference server has passed core functional and disk tests; a full clean-install reproduction, independent backups and several isolation and power tests remain outstanding.

**[Everyday commands and service access](maintenance/quick-reference.md)** · **[Hardware migration](maintenance/hardware-migration.md)** · **[Troubleshooting](maintenance/troubleshooting.md)**

**[In progress / ideas — living project worklog](maintenance/in-progress.md)**

## Why a Tailscale-based home server?

Tailscale is the networking foundation of this guide, not an optional add-on. It connects the server and authorized personal devices through a private, encrypted WireGuard-based network (tailnet), even when they are on different internet connections. No public IP address or inbound router port forwarding is required for the documented setup.

- **Private access:** reach server services through the tailnet, at home or away.
- **Layered security:** combine Tailscale access policies with a Debian host firewall and individual service authentication.
- **Modular by design:** complete the base once, then choose independent service modules.
- **Reuse existing hardware:** start with a spare PC, laptop or mini PC rather than buying dedicated server hardware.

The guide assumes an owner-managed tailnet and requires a Tailscale account and compatible clients. It is not a public web-hosting guide or a fully self-hosted replacement for Tailscale's coordination service. External sharing is deliberately excluded from the recommended policy until isolation is verified. This is an independent community project, not affiliated with or endorsed by Tailscale.

## Start here

Follow the base installation in order until Base Finish. Then stop or select only the optional modules you want. No application service is required to finish the base. Commands identify the device on which they should run. Replace uppercase placeholders before use. GitHub callouts highlight important settings and destructive operations.

You will need a spare server, a Windows preparation computer (for the Rufus walkthrough), a USB drive, wired networking, local console access and a separate copy of any existing important data. Start with [hardware preparation](docs/01-hardware.md), then follow the [Debian and Rufus walkthrough](docs/02-debian-installation.md).

## What you can build

- Private remote connectivity and administration with Tailscale and Tailscale SSH.
- Remote internet routing using a Tailscale exit node.
- Wake-on-LAN using UpSnap.
- Optional remote desktop and game streaming with Sunshine and Moonlight over Tailscale.
- Centralized file synchronization with Syncthing.
- On-demand network storage using Samba, with a protected read-only recovery share.
- Alternative file transfers using SFTP.
- Automatic security updates, disk monitoring and hardware-appropriate power management.

## Architecture

The base is a Debian server connected to your private Tailscale network. The modules below extend it independently; Sunshine runs on a separate Windows host, not on Debian.

```mermaid
flowchart TB
    C["Authorized clients: Windows · Android · other"] --> T["Private Tailscale network"]
    T --> H["Debian home server"]
    H --> B["Base: SSH / SFTP · updates · firewall"]
    H --> D["Optional: Syncthing"]
    H --> N["Optional: Samba NAS"]
    H --> U["Optional: UpSnap"]
    N --> R["Read-only recycle bin"]
    U -->|Wake-on-LAN| G["Windows host: Sunshine"]
    T <-->|Moonlight stream| G
```

The optional storage modules create these directories:

| Directory | Purpose |
| --- | --- |
| `/srv/drive` | Synchronized everyday files |
| `/srv/drive/.stversions` | Server-side Syncthing version history |
| `/srv/storage` | On-demand network storage |
| `/srv/storage/.recycle` | Samba deleted-file recovery |

The reference implementation uses a repurposed single-core laptop with approximately 2.5 GiB usable RAM and a 250 GB hard drive. These are reference specifications, not minimum requirements. More capable hardware is suitable too.

## Base installation

Complete these steps in order to build a minimal, privately administered Debian server.

| Step | Topic |
| --- | --- |
| 01 | [Hardware preparation](docs/01-hardware.md) |
| 02 | [Rufus and Debian installation](docs/02-debian-installation.md) |
| 03 | [System configuration and updates](docs/03-system-optimization.md) |
| 04 | [Networking and DNS](docs/04-networking.md) |
| 05 | [Tailscale private networking](docs/05-tailscale.md) |
| 06 | [Firewall](docs/06-firewall.md) |
| 07 | [Remote administration](docs/07-remote-access.md) |
| Finish | [Base finish](docs/08-base-finish.md) |

## Optional modules

After Base Finish, install only the services you need. The [module catalog](docs/09-module-catalog.md) explains dependencies and suggested combinations.

| Module | Purpose |
| --- | --- |
| [Syncthing](docs/module-01-syncthing.md) | File synchronization |
| [Samba NAS](docs/module-02-nas-storage.md) | On-demand network storage |
| [Portable mod instances](docs/portable-mod-instances.md) | Minecraft Java (Prism), VNV, TTW and The Midnight Ride (MO2) with private Samba archives |
| [Restore portable mod instances](docs/portable-mod-restoration.md) | Restore Minecraft worlds with Prism Launcher or Fallout profiles with MO2 |
| [UpSnap](docs/module-03-wake-on-lan.md) | Remote Wake-on-LAN |
| [Sunshine and Moonlight](docs/module-04-remote-streaming.md) | Remote streaming |
| [Tailscale exit node](docs/module-05-exit-node.md) | Internet routing |
| [Power management and disk health](docs/module-06-power-management.md) | Hardware-specific settings and monitoring |
| [Independent backups](docs/module-07-backups.md) | Planned independent backup setup |

Use the [module verification guide](docs/module-08-verification.md) to test only the services you installed.

## Client setup

- [Windows](clients/windows.md)
- [Android](clients/android.md)

Other platforms have not been independently tested.

## Maintenance and recovery

- [Quick reference](maintenance/quick-reference.md)
- [Maintenance commands and portable mod backups](maintenance/command-reference.md)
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

## License

Original software, including scripts, configuration files and code examples, is licensed under [GNU GPLv3](https://github.com/DTA-Projects/tailscale-home-server/blob/main/LICENSE) (`GPL-3.0-only`).

Original documentation, including this README, guides and diagrams, is licensed under [CC BY-SA 4.0](https://github.com/DTA-Projects/tailscale-home-server/blob/main/LICENSE-DOCS). Credit [DTA-Projects](https://github.com/DTA-Projects/tailscale-home-server), link to the license, indicate changes and share adaptations under the same or a compatible license.

Third-party materials retain their own terms. Earlier versions distributed under the [MIT license](https://github.com/DTA-Projects/tailscale-home-server/blob/3582de8b7243fdc749de0deaa7ba82aec6ff7da1/LICENSE) retain those terms.
