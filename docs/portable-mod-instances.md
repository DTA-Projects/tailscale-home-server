---
description: Archive two portable Mod Organizer 2 installations on Samba and test a restore on another Windows PC.
---

# Portable mod instances

**Iteration 1 complete · December 15, 2026.** The owner successfully launched Viva New Vegas (VNV) and The Best of Times (TTW) from separate portable Mod Organizer 2 (MO2) installations on one Windows desktop. Both use the same Steam installation of Fallout New Vegas. The SMB copy and a restore on another computer still need verification.

## Folder layout

Keep the working `Modding` folder on local storage. Copy that folder into the private [Samba Storage share](module-02-nas-storage.md) to give the archive the same layout. The tree shows the important folders and files. MO2 support files and individual mods are omitted.

```text
Modding/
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

## Launch from Windows

Create shortcuts in the Start menu by opening `shell:programs` with **Win + R**. Point each shortcut to the local executable below. The shortcuts also worked in PowerToys search.

| Shortcut | Target relative to Modding | MO2 base directory relative to Modding |
| --- | --- | --- |
| MO2 - Viva New Vegas (VNV) | `VNV/ModOrganizer.exe` | `VNV/` |
| MO2 - The Best of Times (TTW) | `The Best of Times/MO2/ModOrganizer.exe` | `The Best of Times/` |

VNV uses the profile selector for standard and Extended play. TTW uses its own MO2 instance. Close the game and MO2 before switching instances. Keep saves separate and check the profile-specific save and INI settings before loading a character.

The Steam game directory sits outside this tree. Both lists use xNVSE and the 4GB patch. The TTW manual installation folder was copied from VNV for reference. Compare the xNVSE version and configuration with the working game before deploying those files elsewhere. Avoid overwriting shared game files when switching lists. Keep [VNV's fixed masters and any patched BSAs](https://vivanewvegas.moddinglinked.com/utilities.html) inside its own mods folder. The patcher folder alone does not establish where its output went.

## Recover a profile

After a restore, VNV Extended showed alphabetical priorities even for section separators. Restoring that profile's timestamped files recovered the intended groups and order.

1. Check that the left pane is sorted by **Priority**. If the priorities themselves are alphabetical, close MO2 and copy the entire affected profile folder to a safe location.
2. Use only backups from that profile. Restore a known working `modlist.txt` for left-pane priorities. If the plugin order also needs recovery, restore a matching set of `plugins.txt`, `loadorder.txt` and `lockedorder.txt`. Copy each backup to its original filename without the timestamp. Keep the dated originals.
3. Reopen MO2, select the profile and check the groups, enabled mods and missing master warnings. After testing, use the backup buttons above both panes to create fresh copies. Retain a full profile copy for INIs and local saves.

If the result is wrong, close MO2 and restore the profile copy made in step 1. Never substitute Extended backups for the standard profile.

## Archive and restore test

1. On Windows, close MO2 and the game. Check the size of the local folder in Properties. On the Debian server, run `df -h /srv/storage` over SSH and check the available space. Allow room for other services.
2. Copy the complete folder to `Storage/Modding/` over SMB. Keep the working local copy. If an archive already exists, use a new dated destination to avoid merging versions. Compare file counts and total bytes after transfer.
3. On a second Windows PC with its own compatible game installation, copy the archive to a fresh local directory. Follow the [TTW prerequisites](https://thebestoftimes.moddinglinked.com/essentials.html) or [VNV guide](https://vivanewvegas.moddinglinked.com/) for the selected setup. Check **Settings → Paths** for stale base and managed game paths, then check external tools.
4. Test the utilities and start a new game for each profile. Save and reload a disposable character, then switch instances and repeat. If the test fails, keep the original desktop and archive intact while troubleshooting the new copy.

Keep archives private. Exclude game binaries, mod packages, credentials and saves from Git. Include the library in [independent backup planning](module-07-backups.md).
