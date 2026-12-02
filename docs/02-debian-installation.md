# 02 — Install Debian

[Home](../README.md) · [Previous: Hardware](01-hardware.md)

This chapter describes a recommended fresh installation matching the observed reference system. The original installer choices were not recorded in full; this procedure has not yet been independently tested from a blank disk.

## Prepare installation media

On your existing computer, download the Debian 13 (Trixie) amd64 netinst image from https://www.debian.org/distrib/ . Follow Debian's official verification instructions and verify the image checksum against the authenticated checksum file. Write the image to a USB drive using an image-writing application such as Rufus on Windows. Select the correct USB device: writing the image erases it.

Connect Ethernet to the target machine and boot from the USB using its firmware boot menu. Choose Install or Graphical install; the latter is only the installer interface, not a desktop installation.

## Installer choices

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

## Reference outcome

Debian 13.8 amd64, ext4 root filesystem, disk-backed swap, legacy BIOS/MBR, no desktop task, regular user with sudo, synchronized clock with UTC hardware clock. The reference system has SSH server and laptop tasks recorded; traditional SSH service and socket are now disabled after Tailscale SSH was verified. This is a later security change, not an installer requirement.

## Troubleshooting and rollback

If the installer cannot see a disk or network adapter, check hardware, firmware and Debian's installation guide at https://www.debian.org/releases/trixie/installmanual . If a machine fails to boot, check firmware boot order and whether the installer was booted in the intended mode. Use local console or installer rescue mode for recovery. Repartitioning is destructive and cannot be undone by a simple command; restore from the independent backup if necessary.

Do not disable traditional SSH or change firewall rules until the alternative management path has been tested.
