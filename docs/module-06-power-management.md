# Optional module — Power management and disk monitoring

[Home](../README.md)

Check how your machine reports a power loss before copying these settings. The laptop used here exposes its battery and AC adapter through Linux sysfs. A desktop needs a UPS and compatible monitoring software for the same protection.

## Keep a dedicated server awake

Only on a machine intended to remain awake continuously:

```bash
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
sudo mkdir -p /etc/systemd/logind.conf.d
sudo tee /etc/systemd/logind.conf.d/60-home-server.conf >/dev/null <<'EOF'
[Login]
HandleLidSwitch=ignore
HandleLidSwitchExternalPower=ignore
HandleLidSwitchDocked=ignore
EOF
```

Reboot at a safe maintenance point to apply the logind settings. Ensure ventilation remains adequate with the lid closed. These settings disable normal sleep behavior and are not appropriate for a portable daily-use laptop.

Verify with `systemctl is-enabled sleep.target suspend.target hibernate.target hybrid-sleep.target` (expect masked) and `systemd-analyze cat-config systemd/logind.conf`. To reverse, remove the drop-in, unmask the four targets and reboot.

## Optional AC-loss shutdown

> **Check the battery first.** On December 22, 2026, the reference laptop reported AC online, 0% charge, critical capacity and no charging. Treat available runtime as zero. Leave AC connected. The timer cannot protect a machine that switches off before the script runs. Only use this example with enough verified battery runtime for detection, the grace period and shutdown.

The reference implementation checks AC power about every five seconds and requests a graceful shutdown after 60 seconds without AC. It cancels the countdown if a poll detects AC restoration during the wait. Once a shutdown is requested, let it finish. The example silently skips unreadable AC status. Verify telemetry independently and treat missing or invalid readings as a monitoring failure. This is not a substitute for a tested battery or UPS.

### Size the shutdown window

If downtime is acceptable, start with a short delay that fits the measured runtime. Allow for detection, the delay, another polling interval, scheduling delays, the slowest shutdown under load and a safety margin. A five-second timer does not guarantee a five-second response. If the margin is unknown, keep protection marked unverified.

Use one shutdown controller. If a UPS powers the laptop adapter, the adapter may report AC online throughout a utility outage. Use the UPS signal to trigger shutdown in that setup. Keep any required network equipment powered if relying on a remote controller. Manual startup is a separate decision.

Before a controlled test, verify an independent restore, arrange local access and pause transfers. Record a disposable file's checksum on a separate client. Exercise notification and cancellation with supported test facilities first. With verified backup power, time a supervised graceful shutdown and compare the file after restart. Never cut power to the running host to test durability. See [unexpected power loss](../maintenance/disaster-recovery.md#unexpected-power-loss).

### Identify the adapter

First identify your adapter locally.

```bash
for p in /sys/class/power_supply/*; do
    printf '%s: ' "$p"
    cat "$p/type"
    if [ -r "$p/online" ]; then cat "$p/online"; fi
done
```

Choose the adapter whose online value is 1 on AC and 0 when unplugged. The reference name is ADP0; replace ADAPTER_NAME below. Do not enable this on a machine with an unverified adapter or insufficient battery runtime.

Create `/usr/local/sbin/power-loss-check` using sudo nano:

```sh
#!/bin/sh
set -eu
AC="/sys/class/power_supply/ADAPTER_NAME/online"
STATE="/run/power-loss-start"
GRACE=60
[ -r "$AC" ] || exit 0
STATUS=$(cat "$AC") || exit 0
NOW=$(cut -d. -f1 /proc/uptime)
case "$STATUS" in
    1)
        if [ -f "$STATE" ]; then
            rm -f "$STATE"
            logger -t power-loss "AC restored. Shutdown countdown cancelled."
        fi
        ;;
    0)
        if [ ! -f "$STATE" ]; then
            printf '%s\n' "$NOW" > "$STATE"
            logger -t power-loss "AC disconnected. Starting grace period."
        else
            START=$(cat "$STATE")
            if [ "$((NOW - START))" -ge "$GRACE" ]; then
                [ "$(cat "$AC")" = "0" ] || exit 0
                logger -t power-loss "Sustained AC loss. Shutting down."
                systemctl poweroff
            fi
        fi
        ;;
esac
```

The script uses elapsed uptime rather than wall-clock time; the countdown is stored in volatile /run. Make it root-owned and executable:

```bash
sudo chown root:root /usr/local/sbin/power-loss-check
sudo chmod 755 /usr/local/sbin/power-loss-check
sudo sh -n /usr/local/sbin/power-loss-check
```

Create `/etc/systemd/system/power-loss-check.service`:

```ini
[Unit]
Description=Check AC power and gracefully shut down after sustained power loss

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/power-loss-check
```

Create `/etc/systemd/system/power-loss-check.timer`:

```ini
[Unit]
Description=Check AC power every five seconds

[Timer]
OnBootSec=5s
OnUnitActiveSec=5s
AccuracySec=1s

[Install]
WantedBy=timers.target
```

With AC connected and the correct adapter verified:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now power-loss-check.timer
systemctl list-timers --all | grep power-loss
sudo journalctl -u power-loss-check.service -n 10 --no-pager
```

The timer was enabled and active. All 1,000 sampled service messages were routine starts, completions or deactivations. If these messages crowd out useful history, review the monitoring method before reducing system-wide logging. An RTC alarm can wake a machine at a set time. That result alone cannot establish automatic startup after AC returns. Physical outage shutdown, cancellation and automatic power restoration were not tested. Test only with local access, no active transfers or disk tests, and an independent copy of important data. Firmware recovery after AC restoration varies by machine.

Disable the feature with `sudo systemctl disable --now power-loss-check.timer`; stop any running check and remove the countdown file if needed before re-enabling.

## SMART disk checks

```bash
sudo apt install smartmontools
sudo systemctl enable --now smartmontools
lsblk -o NAME,SIZE,TYPE,MODEL
```

Identify the whole disk (not a partition); replace DEVICE with its name. SATA, USB and NVMe devices may need different support or options.

```bash
sudo smartctl -a /dev/DEVICE
sudo smartctl -t short /dev/DEVICE
sudo smartctl -l selftest /dev/DEVICE
```

For an extended test use `sudo smartctl -t long /dev/DEVICE`, inspect progress using `sudo smartctl -c /dev/DEVICE`, and inspect the self-test log after completion. Avoid rebooting during tests. A passing result does not guarantee future reliability. Keep serial numbers and raw SMART output private.

The reference short tests passed. The extended test completed without error on December 2, 2026. Overall health passed; reallocated, pending, uncorrectable and CRC error counts were zero.

On December 22 the latest extended test still showed a successful result. The SMART daemon was running with a mail directive. No self-test schedule appeared in its configuration. Check the test history and confirm that an alert reaches someone who can act on it. An active daemon alone proves neither.
