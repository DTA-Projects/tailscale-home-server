# 01 — Hardware selection and preparation

[Home](../README.md) · [Next: Debian installation](02-debian-installation.md)

Start with a computer you can leave running. Check that it boots reliably, has a working Ethernet port and has room for the files you plan to keep. The laptop below is an example of what worked here.

## Reference implementation

| Component | Observed configuration |
| --- | --- |
| Machine | Toshiba Satellite C655D |
| Processor | AMD E-240, x86-64, one core and one thread |
| Usable RAM | Approximately 2.5 GiB |
| Storage | 250 GB mechanical SATA disk (232.9 GiB reported by Linux) |
| Network | Wired 100 Mbps Ethernet |
| Boot mode | Legacy BIOS |

The reference machine runs the documented services with substantial spare memory at idle. During a large encrypted SMB transfer, CPU saturation was observed in a single sample, with throughput around 6–7 MB/s. These are observations, not guaranteed performance or minimum requirements.

## Choosing your hardware

A spare laptop, desktop or mini PC with a supported processor, reliable storage and wired networking is a reasonable starting point. A modern multicore processor, SSD and gigabit Ethernet are preferable for concurrent workloads and faster transfers. A laptop battery may provide temporary power during outages, but its condition and runtime must be tested; do not assume it is a reliable UPS.

Choose the Debian installer architecture that matches your processor. This guide uses the amd64 architecture (64-bit Intel/AMD); ARM systems need appropriate images and may require different instructions.

## Before installing Debian

1. Back up any existing files on the target machine to a separate device and verify that you can open them. The installation may erase the entire selected disk.
2. Connect the machine to reliable power, a monitor and keyboard (or use its built-in screen and keyboard).
3. Connect Ethernet to your home router or switch. DHCP is the simplest starting point.
4. Obtain a USB drive for the installer. Writing an installer image will erase its contents.
5. Identify the intended system disk by capacity and model. Disconnect unrelated removable storage and, where practical, other disks to reduce the chance of selecting the wrong one.
6. Check firmware settings and find the boot menu using the manufacturer's instructions. Modern machines generally use UEFI; the reference machine uses legacy BIOS. Do not switch an existing operating system's boot mode without understanding the consequences.

## Inspecting hardware from Debian

Run these commands in a Debian terminal after installation, or in an existing Linux environment where the commands are available. They are read-only.

```bash
uname -m
lscpu
free -h
lsblk -o NAME,SIZE,TYPE,FSTYPE,ROTA,MODEL
ip -br link
```

- `uname -m`: reports the running system architecture; `x86_64` corresponds to Debian amd64.
- `lscpu`: reports processor and logical CPU information.
- `free -h`: reports memory and swap. Focus on available memory, not just free memory.
- `lsblk`: lists storage devices and partitions. A rotational flag of 1 generally indicates a mechanical disk; 0 generally indicates non-rotational storage. Device names vary.
- `ip -br link`: identifies network interfaces. Record the wired interface name locally for later configuration.

Check boot mode:

```bash
if [ -d /sys/firmware/efi ]; then
    echo UEFI
else
    echo "Legacy BIOS (or EFI information unavailable)"
fi
```

Do not publish raw hardware or network outputs containing identifiers. Record only the details needed for your own build.

## Hardware health and readiness

Inspect power cables, ventilation and disk condition. If reusing a disk, run SMART diagnostics where supported (covered in a later chapter). A passing SMART result is not a guarantee against failure. Keep an independent copy of important files.

Proceed to Debian installation only after identifying the correct target disk and confirming existing data is backed up. No disk-changing commands are required in this chapter.

## Verification status

Reference hardware and boot mode were checked on the running Debian system. Alternative hardware has not been independently tested. The extended disk self-test completed without error on December 2, 2026; overall SMART health passed.
