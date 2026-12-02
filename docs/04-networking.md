# 04 — Networking and DNS

[Home](../README.md) · [Previous](03-system-optimization.md)

The reference uses wired Ethernet, DHCP and ifupdown with dhcpcd integration. Other Debian installations may use NetworkManager or systemd-networkd; do not mix configuration methods blindly.

## Identify the network setup

On Debian:

```bash
ip -br link
ip -br addr
ip route
systemctl is-active networking dhcpcd NetworkManager systemd-networkd systemd-resolved
cat /etc/network/interfaces
ls -l /etc/resolv.conf
```

Record the wired interface name privately. The reference uses an ifupdown stanza of the following form (replace WIRED_INTERFACE):

```text
allow-hotplug WIRED_INTERFACE
iface WIRED_INTERFACE inet dhcp
```

Keep the existing loopback and source directives. DHCP assigns the LAN address; it does not need to be static for the Tailscale-based services. Do not restart networking from a remote session without a local recovery path.

## Optional Quad9 DNS on the server

The reference had conflicting DNS management between DHCP and Tailscale. The following approach is specific to ifupdown with dhcpcd and a regular resolv.conf file. If your file is a symlink or another resolver manages it, stop and use that resolver's configuration instead.

After installing and connecting Tailscale as described in the next chapter, use a local console for this change. Back up /etc/dhcpcd.conf and /etc/resolv.conf. Set the server to reject tailnet DNS configuration:

```bash
sudo tailscale set --accept-dns=false
```

Edit /etc/dhcpcd.conf using sudo nano and add this line once:

```text
nohook resolv.conf
```

Replace the regular /etc/resolv.conf with:

```text
# Quad9 malware-blocking DNS
nameserver 9.9.9.9
nameserver 149.112.112.112
nameserver 2620:fe::fe
```

These are public resolver addresses, not personal network addresses. This configuration uses conventional DNS, not encrypted DNS. Disabling accept-dns on the server may prevent it resolving tailnet MagicDNS names; use its peers' Tailscale addresses where necessary. Other clients can keep MagicDNS enabled.

```bash
sudo apt install bind9-dnsutils
dig TXT proto.on.quad9.net +short
getent hosts debian.org
```

The reference Quad9 check returned "do53-udp" after reboot. Confirm name resolution and Tailscale health. If DNS breaks, restore the backed-up files and prior accept-dns setting using the local console; let the original resolver manager resume control.

## Forwarding

IP forwarding is required for the optional exit-node role, not basic NAS access. The Tailscale chapter covers enabling it. The reference persistent settings are IPv4 and IPv6 forwarding enabled; live values should be checked with `sudo sysctl net.ipv4.ip_forward net.ipv6.conf.all.forwarding`.

Do not publish raw interface output, addresses, MAC addresses or resolver search domains.
