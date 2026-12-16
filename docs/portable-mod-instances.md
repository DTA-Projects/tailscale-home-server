---
description: Keep Minecraft Java and Fallout mod instances on local storage, archive them over Samba and test recovery on another PC.
---

# Portable mod instances

**Minecraft Java · December 16, 2026.** The owner reports stable desktop play with Vanilla Plus in Prism Launcher. The Minecraft archive, second-PC restore and world synchronization still need testing.

**Fallout iteration 1 complete · December 15, 2026.** The owner successfully launched Viva New Vegas (VNV) and The Best of Times (TTW) from separate portable Mod Organizer 2 (MO2) installations on one Windows desktop. Both use the same Steam installation of Fallout New Vegas. The SMB copy and a restore on another computer still need verification.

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
├── VNV/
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
└── The Best of Times/
    ├── MO2/
    │   ├── ModOrganizer.exe
    │   └── ModOrganizer.ini
    ├── __Files Requiring Manual Install/
    │   ├── Data/NVSE/nvse_config.ini
    │   ├── FNVpatch.exe
    │   └── nvse_loader.exe
    ├── downloads/
    ├── mods/
    ├── overwrite/
    ├── profiles/
    └── webcache/
```

## Minecraft Java with Prism Launcher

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

## Fallout launches from Windows

Create shortcuts in the Start menu by opening `shell:programs` with **Win + R**. Point each shortcut to the local executable below. The shortcuts also worked in PowerToys search.

| Shortcut | Target relative to Modding | MO2 base directory relative to Modding |
| --- | --- | --- |
| MO2 - Viva New Vegas (VNV) | `VNV/ModOrganizer.exe` | `VNV/` |
| MO2 - The Best of Times (TTW) | `The Best of Times/MO2/ModOrganizer.exe` | `The Best of Times/` |

VNV uses the profile selector for standard and Extended play. TTW uses its own MO2 instance. Close the game and MO2 before switching instances. Keep saves separate and check the profile-specific save and INI settings before loading a character.

The Steam game directory sits outside this tree. Both lists use xNVSE and the 4GB patch. The TTW manual installation folder was copied from VNV for reference. Compare the xNVSE version and configuration with the working game before deploying those files elsewhere. Avoid overwriting shared game files when switching lists. Keep [VNV's fixed masters and any patched BSAs](https://vivanewvegas.moddinglinked.com/utilities.html) inside its own mods folder. The patcher folder alone does not establish where its output went.

## Recover an MO2 profile

After a restore, VNV Extended showed alphabetical priorities even for section separators. Restoring that profile's timestamped files recovered the intended groups and order.

1. Check that the left pane is sorted by **Priority**. If the priorities themselves are alphabetical, close MO2 and copy the entire affected profile folder to a safe location.
2. Use only backups from that profile. Restore a known working `modlist.txt` for left-pane priorities. If the plugin order also needs recovery, restore a matching set of `plugins.txt`, `loadorder.txt` and `lockedorder.txt`. Copy each backup to its original filename without the timestamp. Keep the dated originals.
3. Reopen MO2, select the profile and check the groups, enabled mods and missing master warnings. After testing, use the backup buttons above both panes to create fresh copies. Retain a full profile copy for INIs and local saves.

If the result is wrong, close MO2 and restore the profile copy made in step 1. Never substitute Extended backups for the standard profile.

## Fallout archive and restore test

1. On Windows, close MO2 and the game. Check the size of the local folder in Properties. On the Debian server, run `df -h /srv/storage` over SSH and check the available space. Allow room for other services.
2. Copy the complete folder to `Storage/Modding/` over SMB. Keep the working local copy. If an archive already exists, use a new dated destination to avoid merging versions. Compare file counts and total bytes after transfer.
3. On a second Windows PC with its own compatible game installation, copy the archive to a fresh local directory. Follow the [TTW prerequisites](https://thebestoftimes.moddinglinked.com/essentials.html) or [VNV guide](https://vivanewvegas.moddinglinked.com/) for the selected setup. Check **Settings → Paths** for stale base and managed game paths, then check external tools.
4. Test the utilities and start a new game for each profile. Save and reload a disposable character, then switch instances and repeat. If the test fails, keep the original desktop and archive intact while troubleshooting the new copy.

Keep archives private. Exclude game binaries, mod packages, credentials and saves from Git. Include the library in [independent backup planning](module-07-backups.md).
