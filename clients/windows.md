# Windows client setup

[Home](../README.md)

Install Tailscale from its official download page and sign into the authorized tailnet. Keep the server's Tailscale IP and Linux username privately recorded. Replace SERVER_TAILSCALE_IP and SERVER_USERNAME in examples.

## SMB network locations

1. Connect Tailscale. If you previously mapped Storage or Recycle Bin to drive letters, open **This PC** in File Explorer, right-click each old mapping and choose **Disconnect**.
2. In **This PC**, choose **Add a network location** from the three-dot menu or the context menu. In the wizard, choose **Choose a custom network location** and enter `\\SERVER_TAILSCALE_IP\Storage`.
3. Name it **Storage**. If prompted, sign in with the Samba username and password. Save credentials only on a trusted personal PC.
4. Repeat for `\\SERVER_TAILSCALE_IP\Recycle Bin` and name it **Recycle Bin**. Open both shortcuts from **This PC**.

On the reference Windows client, replacing persistent drive mappings resolved the File Explorer and Firefox file-dialog freezes seen when the server was offline. After switching, check that Explorer and the Firefox file picker open with the server unreachable. Reconnect Tailscale before opening the shortcuts. If SMB is still unreachable, run `Test-NetConnection SERVER_TAILSCALE_IP -Port 445` in PowerShell.

Create a disposable file in Storage, delete it and copy it back from Recycle Bin. The recovery share should deny modifications and deletions.

## Syncthing

Install a trusted Windows build from https://syncthing.net/downloads/ and arrange startup using the distribution's documented method. Open its local dashboard. Follow [the Syncthing chapter](../docs/module-01-syncthing.md) for pairing, local folder setup, listener settings and server address. Only pair the client with the central hub. Keep client versioning disabled if central retention is desired. Verify automatic startup after signing out or rebooting; the exact Windows startup mechanism was not audited.

## Administration and wake

Use PowerShell with OpenSSH for SSH, SFTP and the Syncthing dashboard tunnel as described in [remote access](../docs/07-remote-access.md). Open the UpSnap address in a browser to wake the desktop from another authorized device.

Windows SMB access, file transfers, Syncthing operations and SSH forwarding were tested on the reference client.

## Remote desktop and game streaming (optional)

Install Moonlight on the viewing laptop or desktop. Connect Tailscale, add the Sunshine host using its own Tailscale address (not the Debian server address), and complete PIN pairing on the host. Follow the [complete streaming walkthrough](../docs/module-04-remote-streaming.md) for setup and testing.
