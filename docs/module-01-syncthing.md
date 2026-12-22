---
description: "Set up Syncthing on a Debian home server over Tailscale and verify file synchronization and server-side versioning."
---

# Optional module — Syncthing

[Home](../README.md) · [Remote access](07-remote-access.md)

Use Syncthing for files you want to open even when you’re offline. Pair each device with the server. The server keeps a copy and passes changes to your other devices when they reconnect. For large files you only need occasionally, see [Samba](module-02-nas-storage.md).

## Prepare the server

Complete Tailscale and firewall setup first. Run on Debian as the regular administrative user. This example assumes the account used to run Syncthing is your current user.

```bash
sudo apt update
sudo apt install syncthing
sudo install -d -o "$(id -un)" -g "$(id -gn)" -m 0755 /srv/drive
sudo systemctl enable --now "syncthing@$(id -un).service"
systemctl status "syncthing@$(id -un).service"
```

The Debian package supplies a systemd template service, so it runs at boot without a logged-in desktop session. Do not also start a second instance manually. The reference server uses Syncthing 1.29.5.

## Open the server dashboard

From Windows PowerShell or another client with SSH, substitute your own server username and Tailscale IP:

```bash
ssh -N -L 127.0.0.1:18384:127.0.0.1:8384 SERVER_USERNAME@SERVER_TAILSCALE_IP
```

Keep the terminal open, then browse to http://127.0.0.1:18384/ . Ctrl+C closes the tunnel. Opening and closing this tunnel were tested. Keep the server GUI bound to 127.0.0.1:8384; do not publish it on the internet. Set a private GUI password if other users can access the server or client.

## Configure the server

In Actions > Settings > Connections:

| Setting | Value |
| --- | --- |
| Sync Protocol Listen Addresses | tcp://0.0.0.0:22000 |
| Global Discovery | Off |
| Local Discovery | Off |
| Enable Relaying | Off |
| Enable NAT traversal | Off |

Save. The custom firewall allows incoming sync connections through Tailscale and blocks new TCP connections on the physical LAN. A listener on all interfaces alone is not an access restriction.

Add a folder with these settings (do not create overlapping Syncthing folders):

| Setting | Value |
| --- | --- |
| Folder label | Drive |
| Folder ID | personal-drive |
| Folder path | /srv/drive |
| Folder type | Send & Receive |
| File watcher | Enabled |
| Rescan interval | 3600 seconds |
| File Versioning | Staggered |
| Maximum age | 365 days |
| Versions path | Default (.stversions inside the folder) |

If a default folder was automatically created, inspect its contents before removing its configuration. Do not delete an existing folder containing data.

## Pair clients

Install Syncthing on the client and connect Tailscale. Find each device's Syncthing ID in its own GUI. Exchange IDs privately and add each device on the other side; verify the IDs. Share Drive with the client from the server and accept the invitation on the client. Choose an appropriate local directory and keep the same folder ID. Use Send & Receive, no client versioning, and no untrusted-device encryption password.

In the client's remote device settings for the server, set Addresses to tcp://SERVER_TAILSCALE_IP:22000 (replace the placeholder). The server's remote entries may remain dynamic: clients initiate the connections. Set the client's own listen address to tcp://0.0.0.0:22000, and disable discovery, relays and NAT traversal as on the server. Client firewalls should restrict unwanted inbound connections; an inbound listener is not necessary for the client-initiated hub connection.

Do not enter the server IP in the client's **listen address** field. This attempts to bind the client to another machine's address and causes a listener failure. The reference Windows client initially had this problem; correcting the field restored its listener.

See the client guides for platform-specific steps.

## Test and verify

Create a disposable text file in a client Drive directory. Confirm it appears on the server and another client. Edit it, save, and confirm the changed content propagates. Delete it from a client and inspect server history:

```bash
ls -lah /srv/drive
find /srv/drive/.stversions -type f
sudo ss -ltnp | grep -E ':22000|:8384'
```

The reference passed creation, editing, deletion and version archival tests. Staggered versioning archives incoming changes and deletions, not direct server edits. It does not guarantee a copy of every revision. The history is not independently backed up.

## Troubleshooting and rollback

If a client reports an encryption mismatch, check that both folder types are Send & Receive, that neither device is marked untrusted and that sharing encryption passwords are empty. Do not delete or recreate live folders to fix an unexplained mismatch. Normal Syncthing transfers still use TLS.

For connection failures check Tailscale, the remote device address, firewall and service logs:

```bash
sudo journalctl -u "syncthing@$(id -un).service" -n 50 --no-pager
```

Stop the service before editing its configuration or moving its data. Keep a private copy of configuration and data; do not publish raw config.xml, certificates, private keys or device IDs. For migration, preserve folder IDs and version directories and verify the new path before restarting. Avoid running the same device identity on two servers simultaneously.

Official documentation: https://docs.syncthing.net/
