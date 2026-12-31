---
description: "Connect a Debian home server to your private Tailscale network and verify access from an authorized device."
---

# 05 — Tailscale private networking

[Home](../README.md) · [Previous: Networking](04-networking.md) · [Next: Firewall](06-firewall.md)

## Purpose

Connect authorized devices without router port forwarding. Keep a local console available while changing access policies. The reference uses an owner-only tailnet for private services; external sharing is not yet security-verified.

## Install and connect

On Debian, follow the signed package repository instructions for your Debian release at https://tailscale.com/download/linux . Review the commands before executing them. Install Tailscale, then run:

```bash
sudo systemctl enable --now tailscaled
sudo tailscale up
tailscale ip -4
tailscale status
```

Follow the authentication URL privately. Install Tailscale on your client devices and sign in to the same tailnet. Record the server address privately. Do not publish authentication URLs or raw status output.

## Automatic updates

```bash
sudo tailscale set --auto-update
```

Exit-node advertisement and IP forwarding are not required for the base. Leave them disabled on a fresh base installation; see the [optional exit-node module](module-05-exit-node.md) if needed later.

## Access policy

The following example reproduces the reference owner's access and SSH rule. Replace SERVER_USERNAME with your actual non-root Linux account. Review existing rules in the admin console JSON editor and save a private copy before editing. Do not overwrite unrelated policies in a shared or organizational tailnet. Rules are additive: existing broad grants may defeat intended restrictions.

```json
{
  "grants": [
    {"src":["autogroup:owner"],"dst":["*"],"ip":["*"]},
    {"src":["autogroup:owner"],"dst":["autogroup:internet"],"ip":["*"]}
  ],
  "ssh": [
    {"action":"check","src":["autogroup:owner"],"dst":["autogroup:self"],"users":["SERVER_USERNAME"]}
  ]
}
```

The owner has broad access to private devices. The SSH rule applies to the owner's own user-owned devices and requires check-mode authentication according to Tailscale policy. It does not grant root login. Tagged devices need a different rule.

The reference also contains an external shared-user grant with src autogroup:shared, dst autogroup:internet and ip ["*"]. **Do not enable external sharing based on this guide yet.** Access to private services and the physical LAN, including globally addressed IPv6 hosts, has not been independently verified. An internet-only grant is not a demonstrated LAN isolation boundary. Keep the external grant omitted and devices unshared until a dedicated isolation design and tests are complete.

## Enable Tailscale SSH

```bash
sudo tailscale set --ssh
```

From an authorized client open a new terminal and run ssh SERVER_USERNAME@SERVER_TAILSCALE_IP after replacing both placeholders. Verify sudo access and verify direct root login is denied. Only then consider disabling traditional SSH; see the remote access chapter.

## Verification and rollback

Check tailscale status, tailscale ip and service activity. Test direct owner access. Exit-node checks apply only if that module is installed. The reference server uses its own Quad9 resolver (see the optional section below); clients can retain MagicDNS. Restore the previous policy through the console if a change breaks access. Use the local console to recover service or SSH settings; do not disconnect your only working management session.

## Optional Quad9 DNS on the server

Skip this section if your existing DNS works. The reference had conflicting DNS management between DHCP and Tailscale. The following approach is specific to ifupdown with dhcpcd and a regular resolv.conf file. If your file is a symlink or another resolver manages it, stop and use that resolver's configuration instead.

Only after installing and connecting Tailscale and verifying owner SSH above, use a local console for this optional change. Back up /etc/dhcpcd.conf and /etc/resolv.conf. Set the server to reject tailnet DNS configuration:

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

## Checkpoint

- [ ] Tailscale is connected and a new authorized non-root SSH session works.
- [ ] Direct root login is denied; local recovery access remains available.
- [ ] Package and DNS resolution works, including after any optional resolver changes.

Continue to the [firewall chapter](06-firewall.md). Do not disable conventional SSH before verifying an alternative management path.

Official reference: https://tailscale.com/kb/
