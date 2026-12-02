# Optional module — Sunshine and Moonlight

[Home](../README.md) · [Optional: Wake-on-LAN](module-03-wake-on-lan.md) · [Windows clients](../clients/windows.md) · [Android clients](../clients/android.md)

## Overview

This module lets you wake a Windows gaming or workstation PC remotely and stream its desktop or games to another device. The Debian server sends the wake packet through UpSnap; it does not encode or relay the video stream. Sunshine runs on the Windows host, Moonlight runs on the viewing device, and Tailscale connects them.

```mermaid
flowchart LR
    C[Moonlight client] -->|Tailscale: wake request| S[Debian server / UpSnap]
    S -->|LAN magic packet| H[Windows desktop / Sunshine]
    H <-->|Tailscale: video, audio and input| C
```

> [!IMPORTANT]
> This is optional. Finish the core Tailscale setup first. You need the Windows desktop's Tailscale address, not the Debian server's address, when adding a Moonlight host. An exit node is not required.

## Requirements and downloads

- A Windows 11 host with a supported graphics adapter, working display and current manufacturer GPU driver.
- A Windows laptop, Android phone or another supported Moonlight client.
- Tailscale installed and connected on both endpoints under an authorized account.
- Wired Ethernet on the host is recommended. A working Wake-on-LAN setup is required only if remote power-on is desired.
- [Sunshine releases](https://github.com/LizardByte/Sunshine/releases) — Windows installer matching the host architecture.
- [Moonlight downloads](https://moonlight-stream.org/) — choose the viewing device's platform.
- [Sunshine upstream documentation](https://docs.lizardbyte.dev/projects/sunshine/latest/) and [Moonlight setup guide](https://github.com/moonlight-stream/moonlight-docs/wiki/Setup-Guide) for version-specific changes.

## Part A — Install Sunshine on the Windows host

1. Sit at the Windows computer that will run games or applications. Install or update the GPU driver from its manufacturer if needed, and reboot if prompted.
2. Download the stable Sunshine Windows installer from the release page (not the source code archive or a portable build). For a typical Intel/AMD 64-bit PC, select the AMD64/x64 installer. Read the release notes.
3. Run the installer, review its options and allow the normal Windows service installation. If the installer offers firewall integration, review the rules before allowing access. For controller support, follow the virtual-gamepad driver instructions for the installed Sunshine release; the driver is optional for keyboard/mouse-only use.
4. Open Windows Services (Win+R, type services.msc, press Enter). Locate Sunshine and confirm the service is running and configured to start automatically. Do not launch a second Sunshine instance if the service is running.
5. On the host itself, open a browser and go to:

   **https://localhost:47990/**

6. A certificate warning may appear because Sunshine initially uses a locally generated certificate. Only proceed after confirming you are accessing the local Sunshine instance you just installed at localhost. Create a unique administration username and password, then sign in. Store these credentials privately.
7. Open **Applications** and confirm that a Desktop entry is present. If missing, create an application named Desktop without a launch command so it streams the existing desktop.
8. Review **Configuration**. Keep the default encoder selection initially (automatic hardware encoding where available), disable UPnP/router port mapping, and restrict the management web interface to local access if the installed release provides that setting. Do not expose the management interface to the internet. Save and restart Sunshine if requested.

### Network access

Open PowerShell on the host:

```powershell
tailscale ip -4
Get-Service | Where-Object { $_.DisplayName -match 'Sunshine' }
```

Record the returned Tailscale IPv4 address privately as DESKTOP_TAILSCALE_IP. In Windows Defender Firewall with Advanced Security (wf.msc), inspect the Sunshine inbound rules. Keep only the necessary streaming access from trusted networks, preferably scope it to the actual authorized client Tailscale addresses (update the scope when adding a new client). Do not open port 47990 remotely for pairing; pairing is performed on the host. Never disable Windows Firewall or configure router forwarding to resolve a connection failure.

The default streaming port set, if manual rules are necessary, is TCP 47984, 47989, 48010 and UDP 47998, 47999, 48000, 48002, 48010; consult the installed Sunshine release's port table and create only the rules needed, scoped to authorized clients. Do not alter the Debian firewall for these Windows-host ports.

### Checkpoint A

- [ ] Sunshine starts as a Windows service.
- [ ] Local administration page opens and authentication works.
- [ ] Desktop entry exists.
- [ ] Tailscale is connected and the desktop's private address is recorded.

## Part B — Install Moonlight and pair

On the viewing device:

1. Install Moonlight from the official platform download. On Windows use the normal installer; on Android use the linked app store distribution.
2. Connect Tailscale and confirm that the host is powered on.
3. Open Moonlight and use **Add PC** (usually a plus icon). Enter DESKTOP_TAILSCALE_IP, substituting the actual private address. Automatic discovery may not work across Tailscale; manual entry is intentional.
4. Select the new host tile. Moonlight displays a pairing PIN.
5. On the Windows host, open Sunshine at https://localhost:47990/ and sign in. Open **PIN**, enter the code shown by Moonlight and a recognizable name for the viewing device, and submit it.
6. Return to Moonlight. Select **Desktop** once the application list appears.
7. Verify video, audio, mouse and keyboard. If using a controller, test buttons and axes with a suitable game or Windows controller test.
8. End the session normally from Moonlight. On desktop clients Ctrl+Alt+Shift+Q is the standard quit-stream shortcut. Ending a stream is not the same as shutting down the host.

Repeat the pairing procedure on each new viewing device. Review Sunshine's paired clients periodically and remove ones that are no longer authorized. Never share pairing PINs publicly.

## Part C — Starting streaming settings

These are suggested initial settings, not measured optimum values for the reference installation. Adjust in Moonlight settings before connecting.

| Setting | Starting value |
| --- | --- |
| Resolution | 1920 × 1080, or 1280 × 720 on a slow link |
| Frame rate | 60 FPS, or 30 FPS if necessary |
| Bitrate | 10 Mbps at 1080p; lower on unstable links |
| Video codec | Automatic; try H.264 for compatibility |
| HDR | Off until ordinary streaming is stable |

Choose a resolution supported by the host display. Increase bitrate in small steps only after testing stability. Remote streaming consumes the host's upload capacity. A higher bitrate cannot fix packet loss or a slow relay connection. Keep the host awake while streaming; a sleeping PC cannot run Sunshine.

## Part D — Remote wake and off-LAN test

1. Complete [UpSnap setup](module-03-wake-on-lan.md) and verify a local wake first.
2. Save host work and put the Windows host in a previously tested wakeable power state.
3. On a phone, turn off Wi-Fi and connect Tailscale using cellular data.
4. Open http://SERVER_TAILSCALE_IP:8090/ using the Debian server's private address. Wake the Windows target in UpSnap.
5. Once Windows, Tailscale and Sunshine are available, open Moonlight and select the already paired desktop. Start at a modest bitrate.
6. Verify picture, sound and controls. End the session.

If the host is slow to appear, check that Windows and Tailscale have finished starting. No video traffic needs to pass through the low-powered Debian server when the endpoints connect directly.

## Troubleshooting

### Host offline or stale entry

On the client, confirm Tailscale is connected. On the host, check its current Tailscale address and Sunshine service. From a Windows client, replace the placeholders and run:

```powershell
tailscale ping DESKTOP_TAILSCALE_IP
Test-NetConnection DESKTOP_TAILSCALE_IP -Port 47989
```

A successful ping is not proof that streaming ports work. Check scoped Windows firewall rules if TCP fails. If Moonlight shows an obsolete duplicate host, remove only the stale entry and manually add the current address. Do not reset all pairing state as a first step.

### Pairing fails or error 409

A 409 alone does not identify a unique cause. End any existing stream, confirm Sunshine is running, open its local Troubleshooting/log page and inspect the error. If the failure is related to stale pairing, remove the affected client from Sunshine's paired-client management and the obsolete host entry from Moonlight, then pair again using a new PIN. This requires local access to the host. Do not delete certificates or reinstall Sunshine blindly. If the error persists, consult [Moonlight troubleshooting](https://github.com/moonlight-stream/moonlight-docs/wiki/Troubleshooting).

### Black screen, no audio or poor quality

Check that the host has an active display, a functioning GPU driver, and that Sunshine is capturing the intended display. A powered-off monitor can behave differently depending on hardware; headless display adapters or virtual displays may be needed, but are not part of the tested reference procedure. Confirm the Windows audio output and Moonlight audio settings. Try a lower resolution, frame rate or bitrate; test H.264 and disable HDR. On the client use Moonlight's performance statistics if available. On either endpoint inspect tailscale ping output for direct versus relayed connectivity. Do not bypass tailnet security or forward router ports to force a direct connection.

## Final checkpoint

- [ ] Host can be manually added using its Tailscale address.
- [ ] Pairing succeeds and Desktop streams with working input and audio.
- [ ] Streaming reconnects after host reboot.
- [ ] Wake-on-LAN works from the intended power state.
- [ ] Off-LAN streaming works from an authorized client.
- [ ] No public router forwarding or public administration interface is enabled.

## Verification status

The reference setup has working Windows Sunshine, Moonlight and UpSnap wake functionality. The precise Sunshine release, Windows firewall rule scope, encoder settings, controller setup and a complete fresh installation have not been audited independently. The settings above are a recommended reproduction path based on upstream instructions, not a claim that every setting matches the reference machine. The off-LAN and post-reboot checklist should be repeated on each new client.

[Return to the guide index](../README.md)
