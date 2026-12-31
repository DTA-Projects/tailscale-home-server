# Tailscale-Based Home Server

I built this server on a spare laptop so I could reach my files and wake my desktop while away from home. The laptop runs Debian and stays on. My other devices connect through Tailscale, so the router doesn't need to forward any ports.

[Read the guide](https://dta-projects.github.io/tailscale-home-server/) · [Everyday commands](maintenance/quick-reference.md) · [Troubleshooting](maintenance/troubleshooting.md) · [Work in progress](maintenance/in-progress.md)

## Start here

If you're starting from scratch, begin with [hardware preparation](docs/01-hardware.md). The guide uses a dedicated 64-bit Intel/AMD Debian 13 server. The original machine is an example, not a hardware requirement.

**Before you start:**
- Wired Ethernet, internet access and a Tailscale account you manage.
- Local console access (keyboard and display) for installation and network recovery.
- A spare USB drive and a Windows PC for the documented Rufus workflow.
- An independent copy of any existing data you need to keep.

The full clean-install path has not yet been reproduced on a blank disk. Other hardware, client platforms and networking arrangements may require different instructions. Keep the reference observations separate from your own verification.

**Back up the USB drive and the server disk before you start.** Writing the installer erases the USB drive. The guided installation can erase the server disk.

Follow the [base installation](#base-installation) in order. Once you can sign in over Tailscale after a reboot, you can administer the server and transfer files over SFTP. Stop there if that's all you need.

## Why a Tailscale-based home server?

Tailscale connects your devices on a private network called a tailnet. This guide assumes you manage that network and can install Tailscale on each client. It uses Tailscale's coordination service. External sharing still needs isolation testing, so keep access limited to your own devices.

## What you can build

Choose [Syncthing](docs/module-01-syncthing.md) if you want local copies of your files on several devices. Choose [Samba](docs/module-02-nas-storage.md) if you'd prefer to browse files on the server without downloading the entire folder. You can run both.

For remote gaming, [UpSnap](docs/module-03-wake-on-lan.md) wakes the desktop and [Sunshine and Moonlight](docs/module-04-remote-streaming.md) handle streaming. The desktop runs the game. The laptop can stay on while the desktop sleeps.

## Architecture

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

If you install both storage modules, each keeps its own data and recovery folders.

| Directory | Purpose |
| --- | --- |
| `/srv/drive` | Synchronized everyday files |
| `/srv/drive/.stversions` | Server-side Syncthing version history |
| `/srv/storage` | On-demand network storage |
| `/srv/storage/.recycle` | Samba deleted-file recovery |

The reference implementation uses a repurposed single-core laptop with approximately 2.5 GiB usable RAM and a 250 GB hard drive. These are reference specifications, not minimum requirements. More capable hardware is suitable too.

## Base installation

Replace uppercase placeholders with your own values. Check which device each command runs on.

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

Before changing a working server, use the [development principles and runbook template](maintenance/development.md). The worked example covers adding a Samba share, checking access and recovering if the change fails.

- [Quick reference](maintenance/quick-reference.md)
- [Maintenance commands and portable mod backups](maintenance/command-reference.md)
- [Routine maintenance](maintenance/routine-maintenance.md)
- [Troubleshooting](maintenance/troubleshooting.md)
- [Hardware migration](maintenance/hardware-migration.md)
- [Disaster recovery](maintenance/disaster-recovery.md)
- [Configuration templates](configs/README.md)
- [Project roadmap](maintenance/roadmap.md)

## Security and recovery

Tailscale policy controls which devices can connect. The Debian firewall and each service’s own login settings also apply. Test access from a second device before relying on it away from home.

Syncthing versions and Samba recycled files reside on the same physical disk as the active data. They are **not independent backups**. Samba recycling does not protect against every overwrite or deletion through other protocols. Independent backups are planned; retain another copy of important files.

## Project status

The [roadmap and verification history](maintenance/roadmap.md) records the December 22, 2026 reference-host observations and earlier client tests. The current priorities are independent recovery, power protection and isolation testing; see the [remediation plan](maintenance/remediation.md). Keep access owner-only until isolation tests pass. This project is independent of Tailscale.

See the [roadmap](maintenance/roadmap.md) for verified, configured and planned work, and the [documentation standards](CONTRIBUTING.md) for privacy and reproducibility requirements.

The guide's step-by-step organization is inspired by [Viva New Vegas](https://vivanewvegas.moddinglinked.com/intro.html): explicit prerequisites, sequential instructions, optional modules and verification checkpoints. This project is independent and does not reproduce that guide's content or branding.

Public examples use placeholders instead of real addresses, credentials and device identities. Never commit secrets or raw private server configuration.

## License

Original software, including scripts, configuration files and code examples, is licensed under [GNU GPLv3](https://github.com/DTA-Projects/tailscale-home-server/blob/main/LICENSE) (`GPL-3.0-only`).

Original documentation, including this README, guides and diagrams, is licensed under [CC BY-SA 4.0](https://github.com/DTA-Projects/tailscale-home-server/blob/main/LICENSE-DOCS). Credit [DTA-Projects](https://github.com/DTA-Projects/tailscale-home-server), link to the license, indicate changes and share adaptations under the same or a compatible license.

Third-party materials retain their own terms. Earlier versions distributed under the [MIT license](https://github.com/DTA-Projects/tailscale-home-server/blob/3582de8b7243fdc749de0deaa7ba82aec6ff7da1/LICENSE) retain those terms.
