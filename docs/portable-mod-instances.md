---
description: Keep Minecraft Java and Fallout mod instances on local storage, archive them over Samba and test recovery on another PC.
---

# Portable mod instances

[Home](../README.md) · [Module catalog](09-module-catalog.md) · [Restore guide](portable-mod-restoration.md)

**Moving to a new PC?** Follow [Restore portable mod instances](portable-mod-restoration.md) for Minecraft Java or Fallout, from launcher setup through the first save and reload.

**Fallout 4 · The Midnight Ride (TMR).** Added alongside Viva New Vegas. Both use the Wabbajack layout with `ModOrganizer.exe` at the top of the list folder. [TMR](https://themidnightride.moddinglinked.com/wabbajack.html) launches Fallout 4 through **F4SE**. [VNV](https://vivanewvegas.moddinglinked.com/wabbajack.html) launches **New Vegas**. The owner completed TMR desktop gameplay testing after updating Garden of Eden Papyrus Script Extender from 23.7 to 23.9 to resolve a startup-time fatal error. The folders below use example names for TMR.

**Minecraft Java · December 16, 2026.** The owner reports stable desktop play with Vanilla Plus in Prism Launcher. The SMB comparison passed. Laptop restoration and world synchronization remain open.

**Fallout iteration 1 complete · December 15, 2026.** The owner successfully launched Viva New Vegas (VNV) and The Best of Times (TTW) from separate portable Mod Organizer 2 (MO2) installations on one Windows desktop. Both use the same Steam installation of Fallout New Vegas. Both archives passed the SMB comparison. A second-PC restore is pending.

## Folder layout

Keep the working `Modding` folder on local storage. Copy that folder into the private [Samba Storage share](module-02-nas-storage.md) to give the archive the same layout. The tree shows the important folders and files. MO2 support files and individual mods are omitted.

```text
Modding/
├── Minecraft/
│   └── instances/
│       └── Vanilla Plus/
│           ├── instance.cfg
│           ├── mmc-pack.json
│           └── .minecraft/
│               ├── mods/
│               ├── config/
│               ├── shaderpacks/
│               ├── saves/
│               └── options.txt
├── Viva New Vegas/
│   ├── ModOrganizer.exe
│   ├── ModOrganizer.ini
│   ├── portable.txt
│   ├── __Files Requiring Manual Install/
│   │   ├── Data/NVSE/nvse_config.ini
│   │   ├── FNVpatch.exe
│   │   └── nvse_loader.exe
│   ├── __Vanilla BSAs Patcher/
│   ├── downloads/
│   ├── mods/
│   │   └── Fixed ESMs/
│   ├── overwrite/
│   ├── profiles/
│   │   ├── Viva New Vegas/
│   │   └── Viva New Vegas Extended/
│   └── webcache/
├── The Midnight Ride/
│   ├── ModOrganizer.exe
│   ├── ModOrganizer.ini
│   ├── Files Requiring Manual Install/
│   ├── downloads/
│   ├── mods/
│   ├── overwrite/
│   └── profiles/
├── The Best of Times/
│   ├── MO2/
│   │   ├── ModOrganizer.exe
│   │   └── ModOrganizer.ini
│   ├── __Files Requiring Manual Install/
│   │   ├── Data/NVSE/nvse_config.ini
│   │   ├── FNVpatch.exe
│   │   └── nvse_loader.exe
│   ├── downloads/
│   ├── mods/
│   ├── overwrite/
│   ├── profiles/
│   └── webcache/
└── Wabbajack/
    └── VERSION/  (version-specific installer files)
```

Wabbajack is a shared installation tool alongside the four playable instances. Its version-specific folders were present in the December 22 comparison. Keep it in the private archive if useful for future reinstalls; the directory listing alone does not establish that all its machine-specific state is portable. Sign in locally after restoring any launcher that needs authentication.

## Update the SMB archive with Robocopy

### Quick update for portable installations

Close games and launchers. In Windows PowerShell, replace `ServerIP` with your server's Tailscale address or hostname and adjust the paths. Check that local profiles and saves should overwrite any differing copies on the server. [Preview with /L and check the results](../maintenance/command-reference.md#portable-mod-installations) before copying.

```powershell
robocopy "Z:\Modding" "\\ServerIP\Storage\Modding" /E /Z /XJ /R:2 /W:5 /XF *.log
```

This updates the entire local mod library on the share, skips unchanged files and leaves server-only entries in place. Files outside the source folder need separate recovery steps. Use the four-thread procedure below as an alternative. Run only one copy at a time.

### Second archive update (December 22, 2026)

After testing Fallout 4 with The Midnight Ride, the owner ran the single-threaded Robocopy command above against the entire library. The follow-up output lists Wabbajack alongside the game directories.

| Result | Initial update | Follow-up comparison |
| --- | ---: | ---: |
| Directories scanned | 5,216 | 5,216 |
| Files scanned | 27,269 | 27,271 |
| Files in Copied column | 7,018 | 3 |
| Files skipped | 20,251 | 27,268 |
| Total size (Robocopy's units) | 43.891 GB | 43.891 GB |
| Data in Copied column | 14.412 GB | 16.5 KB |
| Mismatches | 0 | 0 |
| Failures | 0 | 0 |
| Server-only files / directories | 22 / 1 | 22 / 1 |
| Runtime | 3 h 7 min 5 s | 2 min 36 s |

The initial transfer averaged 1,406,410 bytes/s (about 11.25 Mbps). Most existing data was skipped. During troubleshooting, Tailscale reported a direct connection and the server showed sustained I/O wait with frequent disk flushes. Small-file writes to the mechanical HDD were the leading suspected bottleneck; the network was not independently benchmarked.

The initial update completed without errors. The follow-up still reported three files in the Copied column. With `/L` these are proposed copies, not completed transfers. Inspect the filenames and repeat the update and comparison with launchers closed if needed. The 22 extra files (17.15 MB) and one extra directory were intentionally left untouched pending review. No hash comparison or second-PC restore has been completed.

### Previous archive test

**Verified on December 16, 2026.** The desktop owner updated all three folders over SMB. The first incremental transfer copied 184 files (126.25 MB) and skipped 20,181. A later update copied one 14.5 KB file. The owner also checked the corrected Explorer++ paths in the server copy of `ModOrganizer.ini`.

After the owner removed six obsolete USVFS logs from the archive, the final read-only comparison included logs and took 72 seconds.

| Final comparison | Result |
| --- | ---: |
| Directories scanned | 4,508 |
| Files scanned and skipped | 20,365 |
| Total size reported by Robocopy | 29.584 GB |
| Files pending copy | 0 |
| Mismatches, failures and extras | 0 each |

This verifies agreement under Robocopy's file metadata checks. File hashes and a second-PC restore remain untested.

### Preview on Windows

Use PowerShell in the same Windows session that can open the private Storage share. Close both games, Prism and MO2. Confirm the desktop has the versions you want to keep. The update can overwrite server files, including newer saves. Preserve any unique server changes separately before continuing.

For an existing archive, enter the same server name or Tailscale address used in File Explorer. Adjust the source drive and share path for your setup. Use one PowerShell window for all steps.

```powershell
$source = 'Z:\Modding'
$server = Read-Host 'SMB server'
$destination = "\\$server\Storage\Modding"
Get-ChildItem -LiteralPath $destination -Directory | Select-Object Name
robocopy $source $destination /E /XJ /L /NFL /NDL /R:1 /W:2
```

Check that the expected archive folders appear. Stop if the path fails or the preview unexpectedly proposes transferring the entire library. The `/L` switch only lists proposed changes. Remove `/NFL /NDL` to see names locally. Keep addresses and raw output private.

### Copy and check

Run the first line to update the archive. The second line repeats the read-only check.

```powershell
robocopy $source $destination /E /Z /XJ /R:2 /W:5 /MT:4 /NFL /NDL /XF *.log
robocopy $source $destination /E /XJ /L /NFL /NDL /R:1 /W:2
```

The copy includes subdirectories, skips junctions, uses four threads and supports restarting interrupted transfers. It retries twice at five-second intervals. It preserves server-only files. A rename can leave the old name behind. Avoid `/MIR` and `/PURGE` here.

Check both summaries for failures. In the second summary, look for zero pending copies in the **Files** row and zero mismatches. The copy skips `*.log` files while the full comparison includes them. Future log changes can therefore appear. Append `/XF *.log` to the preview and verification commands to compare only the files covered by the update.

Inspect server-only entries before deciding whether to keep them. This read-only filter matches the English Robocopy marker without matching names such as `ExtraGoodies.esp`.

```powershell
robocopy $source $destination /E /XJ /L /FP /R:1 /W:2 |
    Select-String '^\s*\*EXTRA\s'
```

Keep the local source and maintain [independent backups](module-07-backups.md). A repeated copy into the same folder does not preserve previous versions of overwritten files.

## Minecraft Java with Prism Launcher

For a new PC, follow the [Minecraft restoration steps](portable-mod-restoration.md#minecraft-java-with-prism-launcher).

The desktop uses the regular Windows installation of Prism Launcher 12.0.0. In **Settings → General → Folders**, set **Instances** to the local `Modding/Minecraft/instances` directory. Select it as the primary location so new instances go there. Leave the shared [launcher data](https://prismlauncher.org/wiki/getting-started/data-location/) on each PC. Bedrock worlds are outside this setup.

| Vanilla Plus setting | Desktop configuration |
| --- | --- |
| Group | Survival |
| Game and loader | Minecraft Java 26.4 with Fabric Loader 0.20.1 |
| Mods | Fabric API, Sodium, Lithium and Iris Shaders |
| Shader pack | Complementary Reimagined |
| View distance | 32 chunks tested on the desktop. Adjust for the target PC. |

### Archive and test a restore

1. Save and exit the world, then close Prism. Check free space on the [Samba share](module-02-nas-storage.md). Copy the entire `Vanilla Plus` instance into `Storage/Modding/Minecraft/instances/`. Use a dated snapshot if an older copy already exists. Keep the local original.
2. Include the instance metadata alongside the game directory. The tree shows typical contents. Copy the whole folder even if the game directory is named `minecraft` instead of `.minecraft`. Check that the expected worlds are present in `saves` and compare file counts and total bytes.
3. On a second Windows PC, install Prism, sign in locally and enable [automatic Java detection and downloads](https://prismlauncher.org/wiki/getting-started/installing-java/). Choose a local instances directory, close Prism and copy the archived instance into that directory under an unused folder name. Keep accounts and launcher credentials off the share.
4. Reopen Prism with internet access for libraries, game assets and Java. Check the game version, Fabric, mods and shader pack. In a disposable world, save, quit and reload. Confirm an existing world appears in the list before testing a copy of it.
5. If the restore fails, keep the desktop and archive untouched. Check for an extra folder level above `instance.cfg` and for machine-specific Java paths. Retry in a fresh local directory.

An archive captures worlds at copy time. Keep one active copy per world until save synchronization and conflict recovery have been tested. Keep world data private and include it in [independent backups](module-07-backups.md).

## Create a Steam library for modded games

On each Windows PC, install the base game in a local Steam library outside protected folders such as `Program Files (x86)`. Windows permissions there can prevent modding tools from writing to the game directory. Keep the library separate from the portable `Modding` folder you copy to SMB.

If you already have a suitable library, select it when installing the game and skip the setup below.

1. Right-click Steam in the system tray and select **Exit**. Check Task Manager to confirm Steam has closed.
2. Download `steam_library_setup_tool-3.2.exe` from [LostDragonist’s Steam Library Setup Tool releases](https://github.com/LostDragonist/steam-library-setup-tool/releases).
3. Run the tool and select **Add Row**.
4. In **Path**, enter a local folder such as `C:\Games\Steam`.
5. Select **Accept**. If asked to create the folder, choose **Yes**.
6. Select **OK** to close the tool.

Reopen Steam and choose the new library under **Install to** when installing the game. If the library is missing, restart Windows and check again.

Adapted from [ModdingLinked’s A Dragonborn’s Fate setup guide](https://dragonbornsfate.moddinglinked.com/setup.html).

## Fallout launches from Windows

Create shortcuts in the Start menu by opening `shell:programs` with **Win + R**. Point each shortcut to the local executable below. The shortcuts also worked in PowerToys search.

| Shortcut | Target relative to Modding | MO2 base directory relative to Modding |
| --- | --- | --- |
| MO2 - The Midnight Ride (TMR) | `The Midnight Ride/ModOrganizer.exe` | `The Midnight Ride/` |
| MO2 - Viva New Vegas (VNV) | `Viva New Vegas/ModOrganizer.exe` | `Viva New Vegas/` |
| MO2 - The Best of Times (TTW) | `The Best of Times/MO2/ModOrganizer.exe` | `The Best of Times/` |

The original `VNV` folder was renamed to `Viva New Vegas` on both the desktop and the share. When moving this installation, check the shortcut target and working directory, MO2's base directory and the Explorer++ executable and working directory in `ModOrganizer.ini`. The archived INI contains local Windows paths. Adjust them on the restored PC.

VNV uses the profile selector for standard and Extended play. TTW uses its own MO2 instance. Close the game and MO2 before switching instances. Keep saves separate and check the profile-specific save and INI settings before loading a character.

The Steam game directory sits outside this tree. VNV and TTW use xNVSE and the 4GB patch. The TTW manual installation folder was copied from VNV for reference. Compare the xNVSE version and configuration with the working game before deploying those files elsewhere. Avoid overwriting shared game files when switching lists. Keep [VNV's fixed masters and any patched BSAs](https://vivanewvegas.moddinglinked.com/utilities.html) inside its own mods folder. The patcher folder alone does not establish where its output went.

## Recover an MO2 profile

After a restore, VNV Extended showed alphabetical priorities even for section separators. Restoring that profile's timestamped files recovered the intended groups and order.

1. Check that the left pane is sorted by **Priority**. If the priorities themselves are alphabetical, close MO2 and copy the entire affected profile folder to a safe location.
2. Use only backups from that profile. Restore a known working `modlist.txt` for left-pane priorities. If the plugin order also needs recovery, restore a matching set of `plugins.txt`, `loadorder.txt` and `lockedorder.txt`. Copy each backup to its original filename without the timestamp. Keep the dated originals.
3. Reopen MO2, select the profile and check the groups, enabled mods and missing master warnings. After testing, use the backup buttons above both panes to create fresh copies. Retain a full profile copy for INIs and local saves.

If the result is wrong, close MO2 and restore the profile copy made in step 1. Never substitute Extended backups for the standard profile.

## Fallout archive and restore test

1. On Windows, close MO2 and the game. Check the size of the local folder in Properties. On the Debian server, run `df -h /srv/storage` over SSH and check the available space. Allow room for other services.
2. Copy the complete folder to `Storage/Modding/` over SMB. Keep the working local copy. If an archive already exists, use a new dated destination to avoid merging versions. Compare file counts and total bytes after transfer.
3. On a second Windows PC, follow the [portable MO2 restoration guide](portable-mod-restoration.md) for VNV, TTW or TMR.
4. Check the utilities for the selected list and start a new game for each profile. Save and reload a disposable character, then switch instances and repeat. If the test fails, keep the original desktop and archive intact while troubleshooting the new copy.

Keep archives private. Exclude game binaries, mod packages, credentials and saves from Git. Include the library in [independent backup planning](module-07-backups.md).
