---
description: "Set up a Samba NAS on Debian, access it over Tailscale, and verify the read-only deleted-file recovery share."
---

# Optional module — Samba NAS and protected recycle bin

[Home](../README.md) · [Quick reference](../maintenance/quick-reference.md)

Use Samba to browse files on the server without keeping a copy of the whole share on each device. Finish the Tailscale owner policy and firewall steps first. The server used here runs Samba 4.22.11. Keep SMB off the public internet.

## Install and prepare

On Debian, run as the account that will own the storage:

```bash
sudo install -d -o "$(id -un)" -g "$(id -gn)" -m 0750 /srv/storage
sudo install -d -o "$(id -un)" -g "$(id -gn)" -m 0700 /srv/storage/.recycle
sudo apt update
sudo apt install --no-install-recommends samba
sudo systemctl stop smbd.service
sudo systemctl disable --now nmbd.service
sudo cp -a /etc/samba/smb.conf /etc/samba/smb.conf.original
sudo find /usr/lib -type f -name recycle.so
```

If recycle.so is absent, locate the appropriate VFS module package for your distribution before continuing. It was included in the reference installation. Confirm no unrelated shares or Samba users require preserving before replacing the configuration.

## Configure shares

Edit /etc/samba/smb.conf using sudo nano, replacing SERVER_USERNAME in both shares with the actual Linux account. This is the sanitized reference configuration with explicit security defaults:

```ini
[global]
    workgroup = WORKGROUP
    server role = standalone server
    server string = Home Server
    bind interfaces only = no
    hosts allow = 127.0.0.1 ::1 100.64.0.0/10 fd7a:115c:a1e0::/48
    hosts deny = ALL
    smb ports = 445
    disable netbios = yes
    server min protocol = SMB2_02
    map to guest = Never
    unix password sync = no
    usershare max shares = 0
    load printers = no
    printing = bsd
    printcap name = /dev/null
    disable spoolss = yes
    log file = /var/log/samba/log.%m
    max log size = 1000

[Storage]
    comment = Home Server Storage
    path = /srv/storage
    browseable = yes
    read only = no
    guest ok = no
    valid users = SERVER_USERNAME
    create mask = 0640
    directory mask = 0750
    vfs objects = recycle
    recycle:repository = .recycle
    recycle:keeptree = yes
    recycle:versions = yes
    recycle:touch = yes
    recycle:touch_mtime = yes
    recycle:directory_mode = 0700
    recycle:subdir_mode = 0700
    veto files = /.recycle/
    delete veto files = no

[Recycle Bin]
    comment = Deleted File Recovery
    path = /srv/storage/.recycle
    browseable = yes
    read only = yes
    guest ok = no
    valid users = SERVER_USERNAME
```

The two network ranges are Tailscale's shared address ranges, not individual device addresses or authorization boundaries. The host firewall and tailnet access policy are essential. The reference initially tried binding Samba to tailscale0, but only loopback listeners appeared; the above configuration resolved this. It listens on all interfaces, while host restrictions and the firewall limit access. Do not copy it without the preceding firewall configuration.

The recycle module archives SMB deletions; the veto rule hides and blocks the recovery directory within the writable share. A separate read-only share permits recovery by copying. This does not restrict the Linux account through SSH/SFTP and does not protect ordinary overwrites or disk failure. The reference server runs a separate daily cleanup job with a 30-day retention policy.

## Create credentials and start

```bash
sudo testparm -s
sudo smbpasswd -a "$(id -un)"
```

Use a strong, unique Samba password and save it privately. It is separate from the Linux password.

```bash
sudo mkdir -p /etc/systemd/system/smbd.service.d
sudo tee /etc/systemd/system/smbd.service.d/override.conf >/dev/null <<'EOF'
[Unit]
Wants=tailscaled.service
After=tailscaled.service
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now smbd.service
systemctl status smbd.service
sudo ss -ltnp | grep -E ':(139|445)\b'
```

Expect TCP 445, no TCP 139, and nmbd inactive. Ordering does not guarantee that Tailscale is ready at every boot. The reference service restarted successfully after reboot.

## Verify from clients

Connect Tailscale on Windows. Run in PowerShell after substituting addresses:

```powershell
Test-NetConnection SERVER_TAILSCALE_IP -Port 445
Test-NetConnection SERVER_LAN_IP -Port 445
```

Expected: true for Tailscale, false for the physical LAN address. Do not continue if the physical LAN connection succeeds unexpectedly. Add Storage and Recycle Bin as [Windows network locations](../clients/windows.md#smb-network-locations); Android users can use Material Files.

Create a disposable file in Storage, delete it, confirm it appears in Recycle Bin, copy it back to Storage and verify you cannot modify or delete the recycled copy. Confirm .recycle is inaccessible through Storage. Test a cellular connection with Wi-Fi off and Tailscale on. The reference verified Windows and Android access, cellular access, LAN IPv4 blocking, recycling and read-only recovery. External-user isolation is still unverified.

## Recycle bin retention

The reference server runs cleanup daily at 04:00 local time. The two touch settings above update access and modification times when Samba recycles a file. This matters because cleanup checks modification time. A document last edited a year ago should get a new retention window when you delete it today.

On December 22, 2026, the live share had both settings enabled. The cleanup service used `-xdev -type f -mmin +43200 -delete` under `/srv/storage/.recycle`. A second pass used `-xdev -mindepth 1 -type d -empty -delete`. Both passes stay on the same filesystem and the second preserves the recycle root. Files become eligible after 30 days and are removed on a subsequent run. The timer is separate from Samba. Installing the share alone does not schedule cleanup.

If you followed an earlier example, check both settings locally with `sudo testparm -s` before enabling cleanup. Files already in the bin may still have old timestamps. Recover anything you need before the next run. Avoid starting the cleanup service manually to test it.

On Debian, list timers and locate the installed recycle cleanup timer. Substitute its local timer and service names in the remaining commands. These checks are read-only.

```bash
systemctl list-timers --all
systemctl is-enabled RECYCLE_TIMER.timer
systemctl cat RECYCLE_TIMER.timer RECYCLE_SERVICE.service
sudo journalctl -u RECYCLE_SERVICE.service --no-pager -n 30
```

Verify that the timer is enabled and has a next run, that its schedule is daily, and that the cleanup command targets only the recycle directory with the intended 30-day cutoff. After a scheduled run, check the service log for successful completion.

For a functional test, use a disposable copy with a modification date older than 30 days. Confirm the old date on Storage before deleting the copy through SMB. Check that the recycled copy has a fresh modification time, survives the next normal cleanup and can be copied back intact. Leave the system clock and existing archived files alone.

## Example archive

See [Portable mod instances](portable-mod-instances.md) for the Windows folder tree, Minecraft world archives, MO2 profile recovery and second-PC restore tests.

## Maintenance and rollback

See the quick reference for safe manual recycle cleanup. If the share fails, check sudo testparm -s, systemctl status smbd, and sudo journalctl -u smbd -n 50 --no-pager. Do not weaken the firewall to troubleshoot. To disable NAS access, stop and disable smbd. Restore the original configuration only after reviewing its broader default shares and exposure risks. Preserve the data and recycle directories separately from configuration changes.

Official reference: https://www.samba.org/samba/docs/
