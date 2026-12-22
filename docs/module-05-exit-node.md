---
description: "Configure a Debian home server as a Tailscale exit node and verify internet routing from an authorized device."
---

# Optional module — Tailscale exit node

[Home](../README.md) · [Module catalog](09-module-catalog.md)

Set up an exit node if you want websites to see your home internet connection while you travel. You can already use SSH, Syncthing, Samba, UpSnap and Moonlight over Tailscale without this step. Finish the [base checks](08-base-finish.md) first.

## Enable forwarding

On Debian, create /etc/sysctl.d/99-tailscale.conf using sudo nano:

```text
net.ipv4.ip_forward = 1
net.ipv6.conf.all.forwarding = 1
```

```bash
sudo sysctl -p /etc/sysctl.d/99-tailscale.conf
sudo tailscale set --advertise-exit-node
```

The base firewall denies new forwarded connections. To enable the optional role, use a local console and the [firewall guide](06-firewall.md): back up /etc/nftables.conf, uncomment the forwarding rule in its forward chain (using the actual wired interface), validate with sudo nft -c -f /etc/nftables.conf, then apply with sudo nft -f /etc/nftables.conf. Never flush the ruleset. Verify owner SSH still works. Approve the advertised exit node in the Tailscale administration console. The owner internet grant in the base policy permits this optional role. Do not advertise subnet routes.

## Use and verify

On an authorized client, select the server from the Tailscale exit node menu. Verify normal browsing and compare the observed public IP with the server's public egress IP privately. Test IPv6 where available. Disconnect the exit node and confirm that normal private server access still works.

> [!WARNING]
> External-user isolation is not verified. Do not share the exit node with external users on the assumption that an internet-only grant guarantees physical LAN or IPv6 isolation.

To disable advertisement, deselect the exit node on clients and run sudo tailscale set --advertise-exit-node=false on Debian. Remove the forwarding configuration and disable live forwarding only if no other installed workload needs it; review the firewall before changing rules. If no other workload requires that forwarding rule, comment it out again and validate and apply from the local console.

Owner exit-node routing and live IPv4/IPv6 forwarding were verified on the reference server.
