# Android client setup

[Home](../README.md)

Install Tailscale and sign into the authorized tailnet. Record the server's Tailscale IPv4 address privately. The exit node is optional for normal access.

## NAS with Material Files

Install Material Files from a trusted distribution channel. In the sidebar add an SMB server, using the following settings (labels may vary by app version):

| Field | Value |
| --- | --- |
| Host | SERVER_TAILSCALE_IP |
| Port | 445 |
| Username | Your Samba username |
| Password | Your Samba password |
| Domain | Blank unless required by your setup |
| Relative path | Leave blank to browse the server shares |

Open the Storage and Recycle Bin shares and create a shortcut to each. One saved SMB server connection is sufficient. Removing a saved connection is different from deleting a remote folder: use the connection management UI, never delete server folders to remove a shortcut.

Test access with Wi-Fi disabled and cellular data plus Tailscale enabled. Create and delete a disposable file in Storage, then copy it back from Recycle Bin. Confirm deletion from the recovery share is denied. The reference Android client passed cellular access and recovery tests.

## Syncthing

The reference uses Syncthing-Fork. Obtain a maintained trusted Android build and grant only the storage permissions needed for the selected local folder. Follow [the Syncthing chapter](../docs/module-01-syncthing.md) to pair with the hub and accept the Drive folder. Choose a local directory accessible to the app and Material Files. Set the server remote address explicitly; do not pair other clients directly. Check the app's background execution and battery optimization settings if synchronization stops while the screen is off. Test under your preferred battery policy rather than assuming continuous background operation.

Add a Material Files shortcut to the local Drive directory. Unlike Storage, this folder contains local synchronized copies and can be accessed offline. Verify creation, edits and deletion across devices.

## Wake-on-LAN

With Tailscale connected, open http://SERVER_TAILSCALE_IP:8090/ in your browser and optionally add a home-screen shortcut. This was tested on the reference Android phone.

## Remote desktop and game streaming (optional)

Install Moonlight on the phone, connect Tailscale, and pair with the Windows Sunshine host using its Tailscale address. See the [streaming walkthrough](../docs/module-04-remote-streaming.md) for pairing, settings and off-LAN tests.
