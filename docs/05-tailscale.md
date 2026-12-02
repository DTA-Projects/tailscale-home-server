# 05 — Tailscale private networking

[Home](../README.md) · [Previous](04-networking.md)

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

## Optional exit node

Create /etc/sysctl.d/99-tailscale.conf with sudo nano:

```text
net.ipv4.ip_forward = 1
net.ipv6.conf.all.forwarding = 1
```

```bash
sudo sysctl -p /etc/sysctl.d/99-tailscale.conf
sudo tailscale set --advertise-exit-node
sudo tailscale set --auto-update
```

Approve the exit node in the Tailscale admin console. Select it on a client only when internet routing is desired. Do not advertise subnet routes unless intentionally needed. Forwarding and owner exit-node routing were verified on the reference implementation. Auto-update was enabled and verified in preferences.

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

Check tailscale status, tailscale ip, service activity and live forwarding values using sudo sysctl net.ipv4.ip_forward net.ipv6.conf.all.forwarding. Test direct owner access and exit-node browsing. The reference server uses its own Quad9 resolver (see networking chapter); clients can retain MagicDNS. Restore the previous policy through the console if a change breaks access. Use the local console to recover service or SSH settings; do not disconnect your only working management session.

Official reference: https://tailscale.com/kb/
