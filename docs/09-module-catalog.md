# Choose your modules

[Home](../README.md) · [Base finish](08-base-finish.md)

Once the base checks pass, pick the service you need. The numbers in the filenames are for reference. You can install Samba without Syncthing, for example.

| Module | What it adds | Additional prerequisites |
| --- | --- | --- |
| [Syncthing](module-01-syncthing.md) | Local copies of everyday files on multiple devices | Storage space; compatible client |
| [Samba NAS](module-02-nas-storage.md) | On-demand network storage and read-only recycle share | Storage space; SMB client |
| [Portable mod instances](portable-mod-instances.md) and [restoration](portable-mod-restoration.md) | Archive and restore supported portable game instances | Working SMB module and Windows client; sufficient local and server space; second-PC restore remains pending |
| [Wake-on-LAN (UpSnap)](module-03-wake-on-lan.md) | Wake another computer remotely | Wake-capable target on reachable LAN |
| [Sunshine and Moonlight](module-04-remote-streaming.md) | Remote gaming and desktop streaming | Windows host; Moonlight client; UpSnap only for remote wake |
| [Tailscale exit node](module-05-exit-node.md) | Route a client's internet traffic through the server | Internet forwarding; owner authorization |
| [Power management and disk health](module-06-power-management.md) | Always-on behavior, optional AC-loss shutdown, SMART monitoring | Compatible hardware for each feature |
| [Independent backups (planned)](module-07-backups.md) | Proposed versioned backup on separate storage | Separate destination; automated implementation and restore not verified |

## Suggested combinations

- **Private administration only:** base.
- **Personal file cloud:** base + Syncthing.
- **Network storage:** base + Samba.
- **Complete file server:** base + Syncthing + Samba + independent backups when implemented.
- **Remote gaming:** base + Sunshine/Moonlight; add UpSnap if the host must be awakened remotely.
- **Travel internet routing:** base + exit node.

Syncthing and Samba do not require one another. Their data directories are intentionally separate. Remote streaming does not require either file service or an exit node. Do not turn on IP forwarding just to access private services.

## After installation

Use the relevant [Windows](../clients/windows.md) or [Android](../clients/android.md) instructions only for modules you installed. Verify each extension before proceeding to another. Refer to the [service verification checklist](module-08-verification.md) and [quick reference](../maintenance/quick-reference.md).
