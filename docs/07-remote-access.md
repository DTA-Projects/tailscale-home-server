# 07 — Remote administration and SFTP

[Home](../README.md) · [Previous: Firewall](06-firewall.md) · [Next: Base finish](08-base-finish.md)

## SSH

Connect the client to the same authorized tailnet. In Windows PowerShell or a Linux/macOS terminal with OpenSSH installed, run:

```bash
ssh SERVER_USERNAME@SERVER_TAILSCALE_IP
```

Replace placeholders with the Linux username and private Tailscale address. Complete any check-mode authentication request privately. Run sudo whoami and expect root after successful sudo authentication. Type exit to disconnect.

Verify that a separate connection as root is denied. Keep local console access and a working owner SSH session before disabling conventional SSH:

```bash
sudo systemctl disable --now ssh.socket ssh.service
systemctl is-active ssh.socket ssh.service
```

Expect inactive (or not installed). Open another Tailscale SSH connection to verify access remains intact. The reference passed these tests. Tailscale handles SSH on the tailnet independently of traditional sshd. If necessary, recover at the physical console by restoring the prior SSH service configuration; remember the custom firewall blocks physical LAN SSH.

## SFTP

From a client terminal:

```bash
sftp SERVER_USERNAME@SERVER_TAILSCALE_IP
```

Once NAS storage exists, enter the following at the sftp prompt:

```text
cd /srv/storage
pwd
ls
exit
```

The reference Windows client successfully uploaded and downloaded a test file with matching SHA-256 hashes. SFTP uses the Linux account's filesystem permissions, not Samba's share restrictions. Deletions through SFTP bypass the Samba recycle bin; direct server edits also bypass Syncthing's remote-change versioning.

## Private web dashboards

For Syncthing, run from the client terminal:

```bash
ssh -N -L 127.0.0.1:18384:127.0.0.1:8384 SERVER_USERNAME@SERVER_TAILSCALE_IP
```

Keep the terminal open and visit http://127.0.0.1:18384/ in your local browser. Ctrl+C closes the tunnel. Both opening and closing were verified on Windows. The alternate port avoids conflicting with the local Syncthing dashboard. Never expose the server GUI publicly to bypass a forwarding issue.

For UpSnap, connect to the tailnet and open http://SERVER_TAILSCALE_IP:8090/ after substituting your address.

See [quick reference](../maintenance/quick-reference.md).

## Base finish

The administration setup is now complete. Continue to [Base finish](08-base-finish.md). The NAS paths, Syncthing dashboard and UpSnap URL above apply only after their optional modules are installed.
