# 02 — Install Debian

[Home](../README.md) · [Previous: Hardware](01-hardware.md)

This chapter describes a recommended fresh installation matching the observed reference system. The original installer choices were not recorded in full; this procedure has not yet been independently tested from a blank disk.

## Before starting

You need a Windows computer to prepare the installer, an internet connection, a spare USB flash drive (8 GB or larger is a convenient choice), and the target server with a keyboard, display and Ethernet connection. Back up both the flash drive and the server disk before proceeding. The USB creation and Debian installation are separate destructive operations.

### Downloads

| Download | What to select |
| --- | --- |
| [Debian](https://www.debian.org/distrib/) | Stable Debian 13 (Trixie), 64-bit PC (amd64) netinst ISO for an Intel/AMD 64-bit server |
| [Rufus](https://rufus.ie/) | Standard Windows x64 executable for a typical Windows 11 Intel/AMD preparation PC; use the appropriate Windows architecture if different |
| [Debian image verification](https://www.debian.org/CD/verify) | SHA256SUMS and SHA256SUMS.sign from the exact ISO release directory |
| [Gpg4win](https://www.gpg4win.org/) | Optional Windows OpenPGP software for authenticating the checksum file |

> [!IMPORTANT]
> The ISO architecture must match the target **server**, not the computer running Rufus. The netinst image downloads additional packages during installation. Do not download a Windows ISO, ARM image or desktop-specific live image for this procedure.

## Verify the Debian download

Keep the ISO, SHA256SUMS and SHA256SUMS.sign together in Downloads. Follow Debian's verification page to obtain and authenticate the Debian CD signing key (compare its full fingerprint against Debian's published information). If using Gpg4win, open PowerShell in the download directory after installing it:

```powershell
Set-Location "$HOME\Downloads"
gpg --verify SHA256SUMS.sign SHA256SUMS
```

A good signature must be from the expected authenticated signing key. A key trust warning is not itself proof of authenticity; verify the fingerprint. If the signature fails, stop. Then list the ISO files and select the exact name you downloaded:

```powershell
Get-ChildItem *.iso
Get-FileHash -Algorithm SHA256 ".\DEBIAN_NETINST_FILENAME.iso"
Get-Content .\SHA256SUMS
```

Replace DEBIAN_NETINST_FILENAME.iso with the actual filename. Compare the full hash to the line for that exact ISO in the authenticated checksum file (case does not matter). Do not write the ISO if the hashes differ. A matching hash alone checks integrity, not authenticity, unless the checksum file was authenticated.

## Create the bootable USB with Rufus

Perform these steps on the Windows preparation computer, not on Debian.

1. Disconnect other removable drives to reduce the risk of selecting the wrong one.
2. Insert the spare USB drive. In File Explorer, confirm its drive letter and capacity. Copy anything important off it.
3. Launch the downloaded Rufus executable. Accept the Windows administrator prompt only if it is the expected application.
4. In **Device**, choose the USB drive you just inserted. Check its capacity and name again.
5. In **Boot selection**, choose **Disk or ISO image**. Click **SELECT**, locate the Debian netinst ISO and open it.
6. Leave image-derived defaults in place. Rufus may display partition scheme, target system, filesystem and cluster size options before writing. For the Debian hybrid image we will use raw DD writing, which preserves the image's own layout rather than building a new filesystem from these options. Do not assume the reference server's MBR layout must be selected here.
7. Click **START**. When Rufus asks which image-writing mode to use, select **Write in DD Image mode** and confirm.

> [!CAUTION]
> Rufus will erase the selected USB drive. Read the confirmation and verify the selected device one final time. If it is not the intended USB drive, cancel immediately.

8. Confirm the erase prompt. Do not unplug the drive or close Rufus while it writes.
9. When the status returns to **READY** after writing completes, close Rufus and safely eject the drive.
10. Windows may not recognize all partitions on the resulting USB, or may ask to format it. Cancel those prompts. Formatting would destroy the installer.

Debian recommends DD mode for its installation media; it preserves the hybrid ISO as supplied. See [Debian's USB instructions](https://wiki.debian.org/DebianInstall) and the [Rufus website](https://rufus.ie/). If a future Rufus version does not offer DD mode for this image, consult Debian's USB media instructions rather than guessing at a different layout.

## Boot the target server

1. Shut down the target server and connect the installer USB, Ethernet, keyboard and display.
2. Power it on and open the one-time boot menu. The key depends on the manufacturer (often F12, F9, Esc or F11). Check the startup screen or manufacturer's manual.
3. Select the USB entry. For a modern UEFI system, prefer its UEFI USB entry; for legacy-only hardware, use the legacy USB option. The reference Toshiba uses legacy BIOS.
4. At the Debian menu choose **Graphical install** or **Install**. Graphical install only changes the installer interface; it does not install a desktop environment.

### Checkpoint: installer is ready

- [ ] The Debian installer menu appears.
- [ ] Ethernet is connected.
- [ ] The intended internal disk is identified and all needed data is backed up.

If the USB is not listed, try a different direct USB port, verify firmware USB boot support, and recreate the image in DD mode after rechecking the ISO. Do not disable Secure Boot or switch firmware modes indiscriminately; Debian's official amd64 media supports Secure Boot on compatible systems. If the machine still boots its old OS, recheck the one-time boot selection.

## Installer choices

> [!CAUTION]
> The next steps configure the target server's internal disk. USB creation did not install Debian onto that disk. Read each installer confirmation before committing partition changes.

1. Choose your language, keyboard and location.
2. Use wired networking and DHCP initially. Choose a hostname such as `home-server`. Leave the domain blank unless you have a specific domain configuration.
3. For a simple sudo-based setup, leave the root password blank when the installer offers that option, then create a regular user with a strong password. The guide uses `debian` as an example username; substitute your own if different. Keep credentials private.
4. Choose your local time zone and a Debian mirror.
5. For a dedicated server with no existing data to retain, guided partitioning using the entire intended disk and all files in one partition is a simple choice. **This erases the selected disk.** Check its capacity and model before confirming. Do not use this option on a disk containing data you need.
6. Select standard system utilities and SSH server in software selection; deselect Debian desktop environment and all graphical desktop choices. Laptop-specific utilities may be appropriate on a laptop. SSH is useful initially on a trusted network; it will be replaced by Tailscale SSH in a later chapter, only after verifying alternative access.
7. Install the bootloader to the intended system disk according to the installer's prompts and boot mode. Modern UEFI installations may use GPT and an EFI system partition; the reference legacy BIOS system uses MBR. Do not force the reference partition layout on other hardware.
8. Remove the installer USB when prompted and reboot.

## First login

Use the local console to log in as the regular user. Run:

```bash
sudo whoami
cat /etc/os-release
uname -sr
findmnt -n -o TARGET,SOURCE,FSTYPE,OPTIONS /
lsblk -o NAME,SIZE,TYPE,PTTYPE,FSTYPE
ip -br addr
timedatectl status
```

Expect sudo to report root, Debian 13 as the OS, a mounted root filesystem and a working network interface. Do not publish raw network output. If sudo is missing, use the local root console (if a root password was configured) to install sudo and add your regular account to the sudo group; log out and back in before testing. Keep local console access available.

Update packages:

```bash
sudo apt update
sudo apt upgrade
```

Review the proposed changes before confirming. Reboot if needed, then check:

```bash
systemctl --failed
free -h
df -h /
tasksel --list-tasks
systemctl get-default
```

No failed units is the desired result. No desktop environment should be installed. A graphical.target default alone does not prove a desktop is installed; the reference system reports that target despite having no desktop task installed.

## Package sources

The reference system uses Debian trixie, trixie-updates and trixie-security with main and non-free-firmware. Keep the installer-generated official sources rather than replacing them unnecessarily. The installer may use either a traditional sources.list or deb822 .sources files. Tailscale's signed repository is added later.

## Checkpoint: base installation complete

- [ ] Server boots without the installer USB.
- [ ] Regular user can log in and run sudo.
- [ ] Ethernet and package updates work.
- [ ] No desktop environment was selected.
- [ ] No failed systemd units remain unexplained.

Continue to [03 — System configuration and updates](03-system-optimization.md) only after these checks pass.

## Reference outcome

Debian 13.8 amd64, ext4 root filesystem, disk-backed swap, legacy BIOS/MBR, no desktop task, regular user with sudo, synchronized clock with UTC hardware clock. The reference system has SSH server and laptop tasks recorded; traditional SSH service and socket are now disabled after Tailscale SSH was verified. This is a later security change, not an installer requirement.

## Troubleshooting and rollback

If the installer cannot see a disk or network adapter, check hardware, firmware and Debian's installation guide at https://www.debian.org/releases/trixie/installmanual . If a machine fails to boot, check firmware boot order and whether the installer was booted in the intended mode. Use local console or installer rescue mode for recovery. Repartitioning is destructive and cannot be undone by a simple command; restore from the independent backup if necessary.

Do not disable traditional SSH or change firewall rules until the alternative management path has been tested.
