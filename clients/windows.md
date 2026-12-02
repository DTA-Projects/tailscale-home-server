# Windows client setup

[Home](../README.md)

Install Tailscale from its official download page and sign into the authorized tailnet. Keep the server's Tailscale IP and Linux username privately recorded. Replace SERVER_TAILSCALE_IP and SERVER_USERNAME in examples.

## Network drives

In File Explorer, select This PC, open the three-dot menu, choose Map network drive, and select a free drive letter (S: is an example). Enter `\\SERVER_TAILSCALE_IP\Storage`. Enable reconnect at sign-in and use different credentials if needed. Enter the Samba username and unique Samba password; save credentials only on a trusted personal PC. Repeat with a free letter (R: is an example) and `\\SERVER_TAILSCALE_IP\Recycle Bin`. Windows may reuse the same credentials. Never replace an existing drive mapping unintentionally.

Create a disposable file on Storage, delete it, and copy it back from Recycle Bin. The latter must deny modifications and deletions. If a drive appears disconnected at sign-in, verify Tailscale is connected before troubleshooting SMB. In PowerShell, Test-NetConnection SERVER_TAILSCALE_IP -Port 445 checks TCP connectivity.

## Syncthing

Install a trusted Windows build from https://syncthing.net/downloads/ and arrange startup using the distribution's documented method. Open its local dashboard. Follow [the Syncthing chapter](../docs/module-01-syncthing.md) for pairing, local folder setup, listener settings and server address. Only pair the client with the central hub. Keep client versioning disabled if central retention is desired. Verify automatic startup after signing out or rebooting; the exact Windows startup mechanism was not audited.

## Administration and wake

Use PowerShell with OpenSSH for SSH, SFTP and the Syncthing dashboard tunnel as described in [remote access](../docs/07-remote-access.md). Open the UpSnap address in a browser to wake the desktop from another authorized device.

Windows SMB access, file transfers, Syncthing operations and SSH forwarding were tested on the reference client.

## Remote desktop and game streaming (optional)

Install Moonlight on the viewing laptop or desktop. Connect Tailscale, add the Sunshine host using its own Tailscale address (not the Debian server address), and complete PIN pairing on the host. Follow the [complete streaming walkthrough](../docs/module-04-remote-streaming.md) for setup and testing.
