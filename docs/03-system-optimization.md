# 03 — System configuration and automatic updates

[Home](../README.md) · [Previous: Debian installation](02-debian-installation.md) · [Next: Networking](04-networking.md)

Run commands on the Debian server as your regular sudo-enabled user. Keep local console access available.

## Automatic updates

Install the Debian unattended upgrade tools:

```bash
sudo apt update
sudo apt install unattended-upgrades apt-listchanges
```

Create or edit the daily update configuration using `sudo nano /etc/apt/apt.conf.d/20auto-upgrades`. Save with Ctrl+O, Enter, then exit with Ctrl+X.

```text
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
```

Inspect the distribution's existing origins configuration in `/etc/apt/apt.conf.d/50unattended-upgrades`. The reference system allows Debian stable and security origins. To reproduce that policy explicitly, create `/etc/apt/apt.conf.d/60home-server-upgrades` with the following content. The clear directive replaces inherited origin patterns; review any other locally configured origins before using it.

```text
#clear Unattended-Upgrade::Origins-Pattern;
Unattended-Upgrade::Origins-Pattern {
    "origin=Debian,codename=${distro_codename},label=Debian";
    "origin=Debian,codename=${distro_codename},label=Debian-Security";
    "origin=Debian,codename=${distro_codename}-security,label=Debian-Security";
};
Unattended-Upgrade::Automatic-Reboot "true";
Unattended-Upgrade::Automatic-Reboot-WithUsers "true";
Unattended-Upgrade::Automatic-Reboot-Time "04:30";
```

This permits a reboot when required, even if users are connected. Choose an appropriate local maintenance time or set Automatic-Reboot to false if interruption is unacceptable. The timer does not guarantee that a reboot will occur every day. Third-party packages are not automatically covered by this Debian-origin policy.

```bash
sudo systemctl enable --now unattended-upgrades.service
sudo systemctl enable --now apt-daily.timer apt-daily-upgrade.timer
apt-config dump | grep -E '^(APT::Periodic::|Unattended-Upgrade::(Origins-Pattern|Allowed-Origins|Automatic-Reboot))'
systemctl list-timers --all | grep apt-daily
sudo unattended-upgrade --dry-run
```

The effective reference settings were inspected and the service was active. The suggested separate configuration file is a reproducible alternative, not a claim about the original filename. Dry-run testing of this exact fresh-install procedure remains outstanding.

## Limit journal storage

Create the directory and drop-in:

```bash
sudo mkdir -p /etc/systemd/journald.conf.d
sudo tee /etc/systemd/journald.conf.d/60-home-server.conf >/dev/null <<'EOF'
[Journal]
SystemMaxUse=100M
RuntimeMaxUse=50M
EOF
sudo systemctl restart systemd-journald
systemd-analyze cat-config systemd/journald.conf
sudo journalctl --disk-usage
```

These limits constrain persistent and runtime journal storage respectively. Existing active files can affect actual usage. Removing this drop-in and restarting journald restores inherited settings.

## CPU frequency

Inspect before changing anything:

```bash
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors
cat /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
```

The reference hardware uses acpi-cpufreq and schedutil, verified after reboot; no custom governor persistence script was found in the inspected locations. Other processors may use different drivers or expose no cpufreq interface. Do not force an unsupported governor.

## Verification and maintenance

```bash
uptime
free -h
systemctl --failed
sudo journalctl -b -p err --no-pager
```

See [quick reference](../maintenance/quick-reference.md). Laptop sleep and outage handling are covered in the power-management chapter. Do not remove installed packages merely because they appear unnecessary without reviewing dependencies.

Continue to [Networking and DNS](04-networking.md) once your system configuration and automatic updates are checked.
