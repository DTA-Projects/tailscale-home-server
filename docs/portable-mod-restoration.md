---
description: Restore Minecraft Java worlds and Prism instances or Fallout mod lists and MO2 profiles from an SMB archive on a new Windows PC.
---

# Restore portable mod instances on a new PC

[Home](../README.md) · [Module catalog](09-module-catalog.md) · [Archive guide](portable-mod-instances.md)

This is a documented recovery procedure; second-PC restoration has not yet been independently verified. Keep the original copies until you complete the checks below.

Choose one route. For [Minecraft Java](#minecraft-java-with-prism-launcher), start with Prism Launcher and skip Steam. For [Fallout](#fallout-with-mod-organizer-2), start with a local Steam library. In both cases, copy from the server to a fresh local folder. Leave the original archive untouched until you have saved, quit and reloaded successfully.

## Minecraft Java with Prism Launcher

This example restores **Vanilla Plus** from the private SMB archive. The same steps work for another Prism instance if you substitute its folder name. Bedrock worlds use a different format.

### 1. Prepare Prism on the new PC

1. Install [Prism Launcher for Windows](https://prismlauncher.org/download/windows/) and sign in with the Microsoft account that owns Minecraft Java. Keep account files and [launcher data](https://prismlauncher.org/wiki/getting-started/data-location/) on this PC.
2. Under **Settings → General → Folders**, set **Instances** to a local directory such as `C:\Modding\Minecraft\instances`. If you already use Prism, you can keep your current instances directory.
3. In **Settings → Java**, enable [Autodetect Java version and Auto-download Mojang Java](https://prismlauncher.org/wiki/getting-started/installing-java/). Close Prism before copying files.

### 2. Copy the complete instance

1. Connect to Tailscale if needed. In File Explorer, open `\\ServerIP\Storage\Modding\Minecraft\instances`. Replace `ServerIP` with the server hostname or Tailscale address. Use the latest known-good snapshot of the world.
2. Copy the **Vanilla Plus** folder into the local instances directory. If that name already exists, give the incoming folder an unused name such as `Vanilla Plus Restore`. Never merge two copies of a world.
3. Compare file counts and sizes with the source. In the example below, `instance.cfg` and `mmc-pack.json` sit directly inside the instance folder. Some instances use `minecraft` in place of `.minecraft`.

```text
C:\Modding\Minecraft\instances\Vanilla Plus\
    instance.cfg
    mmc-pack.json
    .minecraft\
        config\
        mods\
        saves\
            <world>\level.dat
        shaderpacks\
        options.txt
```

Copying only `saves` leaves out the mod list and loader configuration. Copying the complete instance lets Prism read the archived game and Fabric versions. Keep internet access available for the first launch so Prism can fetch missing Java runtimes, assets and libraries.

### 3. Verify the instance before opening a world

1. Reopen Prism, right-click the restored instance and choose **Edit → Version**. Compare Minecraft and Fabric Loader with the [archived Vanilla Plus setup](portable-mod-instances.md#minecraft-java-with-prism-launcher). Keep the archived versions during recovery.
2. Check **Mods** for Fabric API, Sodium, Lithium and Iris. Launch to the title screen. Confirm Complementary Reimagined appears in the shader menu. Lower render distance or turn shaders off if the new hardware struggles.
3. In **Singleplayer**, check that the expected worlds appear. Create a disposable world, place a block, save and quit. Close Minecraft, relaunch through Prism and verify the block is still there.
4. With Minecraft closed, back up the restored world folder separately before testing an existing world. If Minecraft reports missing mods or asks to convert the world unexpectedly, stop and recheck the instance version and mods.

**Keep one active copy of each world.** An SMB archive captures a point in time. After playing on the new PC, close the game and [archive the updated instance](portable-mod-instances.md#archive-and-test-a-restore) under a fresh dated folder before switching PCs.

### If something is missing

| Symptom | Check |
| --- | --- |
| Instance missing in Prism | Check the configured Instances directory and remove any extra folder level between the instance name and `instance.cfg`. |
| Java fails to launch | In the instance settings, clear any Java override pointing to the old PC and let Prism detect Java again. |
| World missing from Singleplayer | Open the instance’s game folder and check for `saves\<world>\level.dat`. Look for a nested world folder or a different snapshot. |

## Fallout with Mod Organizer 2

Choose the list you archived. Viva New Vegas (VNV) and The Midnight Ride (TMR) use the same Wabbajack layout. Open the copied Mod Organizer 2 (MO2) installation directly without rerunning Wabbajack. The Best of Times (TTW) keeps MO2 in a subfolder.

| List | Game to install | Select in MO2 to play |
| --- | --- | --- |
| [Viva New Vegas](https://vivanewvegas.moddinglinked.com/wabbajack.html) | Fallout: New Vegas | New Vegas |
| [The Best of Times](https://thebestoftimes.moddinglinked.com/essentials.html) | Fallout: New Vegas with the TTW conversion | Tale of Two Wastelands |
| [The Midnight Ride](https://themidnightride.moddinglinked.com/wabbajack.html) | Fallout 4 | F4SE |

VNV and TTW share one New Vegas installation. TMR uses its own Fallout 4 game folder.

**What travels with you?** A complete portable MO2 folder contains the manager, installed mods, profiles and load orders. Steam installs the game separately. Windows runtimes, files placed directly beside the game executable and saves outside MO2 need separate attention.

### 1. Create a local Steam library

If you already have a library outside protected folders such as `Program Files (x86)`, use it and continue to step 2. Otherwise, create one so modding tools can write to the game folder.

1. Exit Steam from the system tray. Check Task Manager to confirm it closed.
2. Download `steam_library_setup_tool-3.2.exe` from [LostDragonist’s releases](https://github.com/LostDragonist/steam-library-setup-tool/releases).
3. Run the tool and select **Add Row**.
4. Enter `C:\Games\Steam` or another local folder under **Path**.
5. Select **Accept**, then **Yes** if prompted to create the folder.
6. Select **OK** to exit. Reopen Steam and confirm the new library is available when installing a game.

Adapted from [ModdingLinked’s A Dragonborn’s Fate setup guide](https://dragonbornsfate.moddinglinked.com/setup.html).

### 2. Prepare the games on the new PC

Install the required Visual C++ redistributables and restart Windows as directed by your list. Follow only the steps for your game.

#### Fallout 4 for The Midnight Ride

1. Follow [TMR Setup](https://themidnightride.moddinglinked.com/setup.html). Install the English Steam edition with [the required DLC](https://themidnightride.moddinglinked.com/intro.html). Leave the High Resolution Texture Pack unchecked.
2. Run the Fallout 4 launcher once through Steam and exit after hardware detection. In Steam, choose **Manage → Browse local files** for Fallout 4. The folder containing `Fallout4.exe` is the game root.
3. Confirm the game version matches the archived F4SE and plugins before restoring root files. Continue to step 3.

#### New Vegas for VNV and TTW

1. Follow the runtime prerequisites in [VNV Setup](https://vivanewvegas.moddinglinked.com/setup.html) or [TTW Setup](https://thebestoftimes.moddinglinked.com/setup.html), including the Visual C++ redistributables. Restart Windows as directed.
2. In Steam, install Fallout: New Vegas with all required DLC into the library from step 1. Match the language and game version used by the archive.
3. Run the New Vegas launcher from Steam, let it detect the hardware and exit. This initializes the game settings and lets tools locate the installation.
4. For TTW, make sure you own Fallout 3 and its DLC. If the archive includes the complete converted mod, continue with the restore. If you need to rebuild it, install a clean copy of Fallout 3 with all DLC, run its launcher once and follow the [TTW conversion instructions](https://thebestoftimes.moddinglinked.com/ttw.html) after copying the instance in step 3 and before patching in step 4. Use a separate empty output folder to preserve the archive.
5. In Steam, right-click New Vegas and select **Manage → Browse local files**. Keep this window open. The folder containing `FalloutNV.exe` is the **game root**.

### 3. Copy the instance from SMB to local storage

Close the game and MO2. Connect to Tailscale if needed and open `\\ServerIP\Storage\Modding` in File Explorer. Replace `ServerIP` with the server hostname or Tailscale address. Choose a known-good snapshot if you keep dated archives.

Copy the **entire** selected folder into a new local folder such as `C:\Modding`. For TTW, copy **The Best of Times**, including everything beside its `MO2` subfolder. Keep the original archive unchanged.

Alternatively, run this PowerShell example once per instance. Set `$instance` to `'Viva New Vegas'`, `'The Midnight Ride'` or `'The Best of Times'`. The server is the **source** during restoration.

```powershell
& {
    $instance = 'Viva New Vegas'
    $source = "\\ServerIP\Storage\Modding\$instance"
    $target = Join-Path 'C:\Modding' $instance
    if (Test-Path -LiteralPath $target) { throw 'Choose a new destination to avoid merging instances.' }
    robocopy $source $target /E /Z /XJ /R:2 /W:5
    if ($LASTEXITCODE -ge 8) { throw 'Copy failed. Review the Robocopy output before continuing.' }
    robocopy $source $target /E /XJ /L /R:0 /W:0
    if ($LASTEXITCODE -ne 0) { throw 'Review differences before opening MO2.' }
}
```

The second pass lists differences without writing. It compares file metadata, not file contents. If you copied manually, compare folder sizes and file counts. Check for `ModOrganizer.ini`, the executable, any portable marker such as `portable.txt`, and the populated `mods` and `profiles` folders. Preserve `overwrite` and any separate custom paths from the original PC.

### 4. Restore game-root utilities

#### Fallout 4 only

1. Open the restored TMR folder and find **Files Requiring Manual Install** (the name may start with underscores). Copy its contents into the Fallout 4 game root following [TMR Root Mods](https://themidnightride.moddinglinked.com/wabbajack.html).
2. Confirm `f4se_loader.exe` is beside `Fallout4.exe`. Skip the New Vegas utilities and go to step 5.

#### New Vegas only

For VNV, use the contents of its **Files Requiring Manual Install** folder as described in [VNV Root Mods](https://vivanewvegas.moddinglinked.com/wabbajack.html). Check the following items before moving on.

Use [VNV Utilities](https://vivanewvegas.moddinglinked.com/utilities.html) or [TTW Essential Mods](https://thebestoftimes.moddinglinked.com/essentials.html) to match the working setup. The archived `__Files Requiring Manual Install` folder is a reference. The TTW copy came from VNV, so check versions and configuration before using it.

1. Extract the complete compatible xNVSE release into the game root. Check that `nvse_loader.exe` and its companion DLLs sit beside `FalloutNV.exe`. Restore any required custom `Data\NVSE\nvse_config.ini` after comparing it with the working installation.
2. For a fresh Steam executable, place `FNVpatch.exe` beside `FalloutNV.exe` and run it. Confirm the patcher reports success and creates `FalloutNV_backup.exe`.
3. If both instances use this game root, apply shared utilities once. Keep VNV’s Fixed ESMs and patched BSA files in VNV’s own mods folder. If only the BSA patcher was archived, follow the VNV instructions for generating output as an MO2 mod.

### 5. Open the restored copy and fix paths

Start the copied executable directly. You do not need a fresh MO2 installation. If MO2 prompts you to create an instance or shows an empty list, stop and check the folder layout and portable configuration before saving changes.

| Instance | Open from C:\Modding | Base directory |
| --- | --- | --- |
| VNV | `Viva New Vegas\ModOrganizer.exe` | `C:\Modding\Viva New Vegas` |
| TMR | `The Midnight Ride\ModOrganizer.exe` | `C:\Modding\The Midnight Ride` |
| TTW | `The Best of Times\MO2\ModOrganizer.exe` | `C:\Modding\The Best of Times` |

1. If prompted to locate the game, select Fallout 4 for TMR or New Vegas for VNV and TTW.
2. In **Settings → Paths**, check the base directory against the table. Confirm that Mods, Profiles, Downloads and Overwrite resolve to the copied directories. Keep working relative paths. Replace references to the old drive, user or network share.
3. Check the managed game path points to `Fallout4.exe` or `FalloutNV.exe` in the correct game root. Open **Edit Executables** and check **Binary** and **Start in** for the game, launcher and tools such as Explorer++. Restart MO2 and confirm the paths persist.
4. Select the original profile. For VNV and TMR, match the original standard or Extended profile. For TTW, confirm **Tale of Two Wastelands** is enabled in the left pane and its plugins appear on the right. Use **Open in Explorer** on the mod to check the converted files before rebuilding anything.
5. Sort the left pane by **Priority** and compare the enabled mods and plugin order with the source. Resolve missing masters first. If priorities became alphabetical, follow [Recover an MO2 profile](portable-mod-instances.md#recover-an-mo2-profile) before launching.

### 6. Check saves and test each profile

1. In MO2’s profile manager, check the profile-specific saves and INI options against the original PC. With local saves enabled, look under `profiles\<profile>\saves`. Otherwise, check the original PC’s `Documents\My Games\FalloutNV\Saves` or `Documents\My Games\Fallout4\Saves`. Back up existing saves on both PCs before copying any missing files. Keep each `.fos` with its matching `.nvse` or `.f4se` co-save when present.
2. Leave Steam running. **For TMR**, open Fallout Launcher and Bethini Pie through MO2, review resolution and High FPS Physics Fix for the new monitor using the [TMR game settings](https://themidnightride.moddinglinked.com/wabbajack.html), then run **F4SE** through MO2. If F4SE is absent, check the root files and executable paths before continuing. **For VNV or TTW**, enable **ML Utilities Checker** as described in the relevant guide from step 4. In MO2, select **New Vegas** for VNV or **Tale of Two Wastelands** for TTW and click **Run**. Wait at the main menu for the result. Resolve failures, exit, disable the checker and relaunch through MO2.
3. Start a disposable character, make a manual save and quit completely. Reopen the same profile through MO2 and reload the test save. Verify the resolution and controls on the new hardware.
4. Close the game and MO2 before switching instances. Repeat for each restored profile. Keep VNV and TTW saves separate.
5. Once the checks pass, [recreate local shortcuts](portable-mod-instances.md#fallout-launches-from-windows) and load a copy of an existing character with its original profile. Keep the source PC and SMB archive intact until you confirm the character loads correctly.

**If a test fails**, leave the backup untouched. Check the selected profile, paths and missing masters first. If the restored copy needs replacing, close MO2, set that copy aside and restore into a fresh folder. Do not run the normal PC-to-server backup command during recovery.
