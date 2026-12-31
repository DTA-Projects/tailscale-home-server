# 04 — Networking and DNS

[Home](../README.md) · [Previous: System configuration](03-system-optimization.md) · [Next: Tailscale](05-tailscale.md)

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

Keep the existing working DNS configuration for the base setup. The reference's optional Quad9 configuration requires Tailscale to be installed first; follow the [DNS option in the next chapter](05-tailscale.md#optional-quad9-dns-on-the-server) only after Tailscale is connected.

## Forwarding

IP forwarding is required for the optional exit-node role, not basic NAS access. The [optional exit-node module](module-05-exit-node.md) covers enabling it. The reference persistent settings are IPv4 and IPv6 forwarding enabled; live values should be checked with `sudo sysctl net.ipv4.ip_forward net.ipv6.conf.all.forwarding`.

Do not publish raw interface output, addresses, MAC addresses or resolver search domains.

## Checkpoint

Confirm that the wired interface has an address and your existing DNS resolves a public hostname (for example, `getent hosts debian.org`). Keep local console access. Do not change resolver management or enable forwarding unnecessarily. Continue to [Tailscale](05-tailscale.md) once networking works.
