---
description: "Set up UpSnap on your Debian home server to wake a compatible computer over the local network from an authorized Tailscale device."
---

# Optional module — Wake-on-LAN with UpSnap

[Home](../README.md) · [Remote access](07-remote-access.md)

When you’re away from home, open UpSnap over Tailscale and choose the computer you want to wake. The Debian server sends the wake packet on your home network. Once the computer starts, use a separate app to connect to it.

## Prepare the target computer

Use wired Ethernet and check the motherboard's firmware for Wake-on-LAN or PCIe wake support. In Windows Device Manager, inspect the Ethernet adapter's Power Management and Advanced tabs for wake-on-magic-packet options. Supported settings and power states vary by hardware. If shutdown wake fails, investigate Windows Fast Startup and firmware power-saving settings. Test locally first. Record the target Ethernet MAC address privately using Get-NetAdapter in PowerShell.

## Install UpSnap

The reference uses native UpSnap 5.7.3 on amd64, not Docker. Download the matching Linux release asset from https://github.com/seriousm4x/UpSnap/releases . Verify the publisher's checksum or signature if available; do not execute an untrusted binary. Extract the archive on Debian and identify the executable. Asset names and supported architectures vary by release; these steps assume the extracted executable is named upsnap and is in your current directory.

```bash
sudo useradd --system --user-group --shell /usr/sbin/nologin upsnap
sudo install -d -o root -g root -m 0755 /opt/upsnap
sudo install -o root -g root -m 0755 ./upsnap /opt/upsnap/upsnap
sudo install -d -o upsnap -g upsnap -m 0755 /var/lib/upsnap
/opt/upsnap/upsnap --version
tailscale ip -4
```

If the account already exists, inspect it rather than recreating it. The executable is root-owned; only the dedicated service account needs write access to its data directory.

## Create the service

Use sudo nano to create /etc/systemd/system/upsnap.service. Replace SERVER_TAILSCALE_IP with the address just obtained.

```ini
[Unit]
Description=UpSnap Wake-on-LAN Server
After=network-online.target tailscaled.service
Wants=network-online.target
Requires=tailscaled.service

[Service]
Type=simple
User=upsnap
Group=upsnap
WorkingDirectory=/var/lib/upsnap
Environment=UPSNAP_PING_PRIVILEGED=FALSE
ExecStart=/opt/upsnap/upsnap serve --http=SERVER_TAILSCALE_IP:8090 --dir=/var/lib/upsnap
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/upsnap

[Install]
WantedBy=multi-user.target
```

The reference uses unprivileged ping to avoid permission errors without granting additional capabilities. The GUI binds only to the server's Tailscale address. Startup ordering is not a readiness guarantee; restart-on-failure permits retries.

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now upsnap
systemctl status upsnap
sudo ss -ltnp | grep ':8090'
```

## Configure and test

From an authorized Tailscale client, open http://SERVER_TAILSCALE_IP:8090/ after substitution. Complete the application's initial administrator setup privately. Add the target computer using its actual local network details and MAC address. Keep the target on the same reachable LAN; broadcasts and wake behavior may differ across routers and VLANs.

Shut down or sleep the target only after saving work. Send a wake request and verify the target powers on. The reference passed a wake test from an Android phone. Remote desktop access was separately tested using Sunshine on Windows and Moonlight on a client. Continue to the optional [Sunshine and Moonlight module](module-04-remote-streaming.md) to install, pair and test streaming.

## Troubleshooting and rollback

Inspect sudo journalctl -u upsnap -n 50 --no-pager if startup fails. Verify the bind address and Tailscale status. If wake fails, check the target's firmware, Ethernet adapter and local network before modifying firewall rules. Do not expose the UI publicly. Disable the service with sudo systemctl disable --now upsnap if no longer needed. Keep /var/lib/upsnap private and backed up before upgrades; it may contain device details and authentication information.

The service file, binary version, ownership and reference wake behavior were verified. Fresh installation using these generalized download steps has not yet been independently repeated.
