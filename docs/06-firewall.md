# 06 — Host firewall (nftables)

[Home](../README.md) · [Previous: Tailscale](05-tailscale.md) · [Next: Remote administration](07-remote-access.md)

## Safety first

This configuration is for a dedicated Debian server whose private services are reached through Tailscale. It drops new physical LAN connections, including conventional SSH. The base denies new forwarded connections; the optional exit-node module adds the reference forwarding rule; it is **not** a verified external-user isolation firewall. Do not share the exit node externally until isolation is independently established.

Use a physical console with working sudo access. Verify Tailscale SSH first. Never flush the entire ruleset: Tailscale manages its own firewall rules. Do not use this template on a machine with other firewall managers or unrelated routing requirements without adapting it.

## Prepare

```bash
sudo apt install nftables
ip -br link
sudo nft list tables
sudo cp -a /etc/nftables.conf /etc/nftables.conf.before-home-server
```

Identify the actual Ethernet interface. Check that no unrelated firewall uses the home_firewall table. Back up existing firewall settings privately. If an existing policy must be preserved, stop and reconcile it instead of replacing it.

Edit /etc/nftables.conf using sudo nano. Replace every WIRED_INTERFACE occurrence with your interface name. Port 41641 is the reference Tailscale UDP listener; verify your installation uses it.

```nft
#!/usr/sbin/nft -f
table inet home_firewall
delete table inet home_firewall
table inet home_firewall {
    chain input {
        type filter hook input priority 10; policy drop;
        iifname "lo" accept
        ct state invalid drop
        ct state established,related accept
        iifname "tailscale0" accept
        ip protocol icmp accept
        meta l4proto ipv6-icmp accept
        iifname "WIRED_INTERFACE" udp sport 67 udp dport 68 accept
        iifname "WIRED_INTERFACE" udp sport 547 udp dport 546 accept
        iifname "WIRED_INTERFACE" udp dport 41641 accept
    }
    chain forward {
        type filter hook forward priority 10; policy drop;
        ct state invalid drop
        ct state established,related accept
        # Optional exit-node forwarding: see exit-node module.
    # iifname "tailscale0" oifname "WIRED_INTERFACE" accept
    }
    chain output {
        type filter hook output priority 10; policy accept;
    }
}
```

The initial table declaration and deletion replace only this custom table. Input permits loopback, established traffic, authorized tailnet traffic, ICMP, DHCP and the Tailscale transport port. Tailscale policy remains essential because the host trusts traffic arriving on tailscale0. ICMP is intentionally allowed on physical interfaces. Outbound traffic is unrestricted.

## Prevent global flush on service stop

```bash
sudo mkdir -p /etc/systemd/system/nftables.service.d
sudo tee /etc/systemd/system/nftables.service.d/override.conf >/dev/null <<'EOF'
[Service]
ExecStop=
ExecStop=-/usr/sbin/nft delete table inet home_firewall
EOF
sudo systemctl daemon-reload
sudo nft -c -f /etc/nftables.conf
systemctl cat nftables.service
```

Do not proceed if validation fails. This override changes the service stop action to delete only the custom table.

## Apply from the local console

For a fresh setup with no previous custom table, use the following. Keep the console open throughout.

```bash
sudo nft -f /etc/nftables.conf
sudo systemctl enable nftables
sudo systemctl start nftables
sudo nft list table inet home_firewall
systemctl --failed
```

Verify a new Tailscale SSH connection and DNS resolution. Once Samba is installed, test TCP 445 using the server Tailscale address (expected success) and physical LAN address (expected failure). Verify exit-node routing if enabled. Reboot only after all active transfers and disk tests finish.

## Recovery and future changes

If a new custom table locks out clients, use the local console to remove only that table with sudo nft delete table inet home_firewall. This removes the custom protection; do not leave the server exposed. Disable the custom service at boot if necessary, restore the prior configuration and override state, and correct the rules before applying again. Never blindly restore a full ruleset snapshot containing Tailscale-managed chains.

For changes to an existing custom firewall, save the previous custom configuration, validate it and the proposed change, and arrange a tested timed rollback or physical console before applying. Do not perform remote-only changes without a recovery path. A universal remote rollback procedure has not been independently tested.

## Verification status

The base example omits the optional exit-node forwarding rule. The full reference configuration included that rule; its persistent and active custom rules matched, syntax validation passed, and nftables was active after reboot. SMB access via Tailscale succeeded and direct physical LAN IPv4 SMB access failed. External-user isolation and broader LAN/IPv6 isolation remain unverified.

Continue to [Remote administration and SFTP](07-remote-access.md) only after verifying a new authorized Tailscale SSH session and functioning DNS.
