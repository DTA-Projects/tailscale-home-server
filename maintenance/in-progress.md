# In progress / ideas

Last updated December 22, 2026.

Use this page to track unfinished work. For features already tested on the server, check the [roadmap](roadmap.md).

## Next build session

Use the [development workflow and runbook](development.md) for each stage. These steps are planned.

1. **Audit the original Toshiba first.** Compare the base guide and installed modules with the running system in one read-only pass. Check access, firewall, storage, permissions, services and timers. Keep raw output private. For each difference, record the expected state, observed behavior and whether the guide or host needs attention. Make corrections separately and retest before reusing the baseline.
2. **Bring up the compute host.** Verify desktop SSH access and hardware, then apply the common base in batches. Confirm a new Tailscale login and reboot persistence before relying on remote access.
3. **Test storage before media.** Add a separate Samba share on the compute host for media. Leave the Toshiba archive in place. Verify a client transfer and reconnect after reboot before adding Jellyfin. Schedule dedicated game servers and local AI separately.
4. **Prepare for replacement.** Rehearse the verified steps on clean hardware before automating them. Keep host-specific settings separate and test a restore before retiring the original laptop.

## Active verification

- [ ] Enable the [local privacy hook](../CONTRIBUTING.md#automatic-privacy-check) in the Ubuntu development clone and confirm it catches a synthetic staged example before pushing.

- [ ] Test external exit-node access with a separate authorized account: internet access must work; server services, other tailnet devices and home LAN must remain inaccessible.
- [ ] Complete the second RTC wake/power recovery experiment. Initial scheduled wake after shutdown succeeded in a user-reported test; actual AC-loss recovery is not yet established.
- [ ] Validate power-loss shutdown, cancellation, restoration and service/client reconnection. Document only reproducible results.

## Secondary compute host

**Decision (2026-12-20).** Keep Debian 13 on bare metal. The always-on server retains storage, network access and the proposed wake portal. The second host will run dedicated game servers, media services, on-demand local AI and a trial of remote gaming. A single OS lets these workloads share CPU, memory and GPU capacity without assigning the discrete GPU to a single VM.

**Reported setup.** Debian 13.7 is installed and the SSH service is active. The first desktop login is pending. No streaming session, guest access or hosted workload has been verified on this machine.

**Storage plan (2026-12-22).** The original host keeps its existing shares. The compute host will also provide media storage. Confirm its disk layout and available capacity before choosing the share path.

### Implementation and tests

- [ ] Connect from the desktop over the LAN. Verify the SSH host key against the local console and confirm the installed release and hardware. Test Tailscale access and firewall rules before restricting the original login path.
- [ ] Establish idle resource usage and verify the graphics drivers and hardware video encoding. Evaluate Intel Quick Sync for Jellyfin and NVIDIA encoding for Sunshine.
- [ ] Test one unprivileged gaming session with Steam, Proton and Sunshine. Connect from Moonlight over Tailscale. Check controls, audio and reconnection. Keep administration and private storage outside the gaming account's access.
- [ ] Launch unmodified New Vegas first. Test **copies** of the [portable MO2 instances](../docs/portable-mod-instances.md) in order: Viva New Vegas Standard, Extended, then The Best of Times (TTW). Preserve the original installations and SMB archive. Check DLC availability, paths, xNVSE, patches, load order and save isolation. Start a fresh save per profile and reload after restarting the session. Record failures before deciding whether to rebuild.
- [ ] Compare dedicated server performance alone and during streaming. Monitor server tick times, stream latency, GPU memory and dropped frames. Start with local AI stopped during streaming. Include active streams and AI jobs in idle shutdown checks before enabling automatic power management.

## Next development

### Portable Mod Instances / Game Mod Library

**Fallout iteration 2 / SMB update (2026-12-22).** The owner reports successful TMR desktop gameplay after upgrading GOESE to 23.9. The incremental update covered four playable installations plus Wabbajack. It copied 7,018 files with no failures or mismatches. The follow-up comparison listed 27,271 files and three in the Copied column, plus 22 extra files and one extra directory. See [transfer results](../docs/portable-mod-instances.md#second-archive-update-december-22-2026). Inspect the three reported files and server-only entries; confirm metadata agreement and complete second-PC recovery testing before marking the expanded archive verified.

**SMB archive verified (2026-12-16).** The owner renamed VNV to Viva New Vegas on both systems, confirmed the archived Explorer++ paths and tested [incremental Robocopy updates](../docs/portable-mod-instances.md#update-the-smb-archive-with-robocopy). The final metadata comparison covered 20,365 files with no pending transfers, mismatches, failures or extras.

**Minecraft added (2026-12-16).** The owner reports stable Vanilla Plus survival play on the Windows desktop. The [Prism setup and restore test](../docs/portable-mod-instances.md#minecraft-java-with-prism-launcher) cover the local instance layout and private SMB archive.

- Restore the Minecraft snapshot from SMB to a fresh laptop directory. Test shader loading and a disposable world save/reload before considering Syncthing for closed worlds.
- Keep the proposed Hypixel 1.8.9 setup in a separate instance. It has not been tested.

**Fallout iteration 1 complete (2026-12-15).** The owner launched VNV and TTW on the same Windows desktop, restored VNV profile ordering and tested separate shortcuts. See the [folder tree and recovery procedure](../docs/portable-mod-instances.md).

- Restore TTW to the laptop and confirm game paths, root dependencies, utilities, gameplay and save recovery. Test both VNV profiles separately. Keep local installations for play.
- Plan snapshot naming, hash verification, storage capacity and retention. Verify the shared game files and VNV BSA output before automating anything.
- Add the laptop to the trusted Syncthing mesh with the desktop and always-online server. Use separate per-game save folders, including MO2 profile-specific saves where applicable; identify actual save locations before configuring. Enable versioning on an appropriate peer, test with disposable saves, and avoid concurrent play or switching devices before sync completes. Do not synchronize live MO2 installations wholesale.
- Restrict SMB and save folders to authorized personal devices; no guest access. Include the library and saves in independent backup planning. No new server daemon is required for the initial module.
- Plan an optional PowerShell restoration helper with a shared prerequisite checker and per-game manifests for portable MO2 packages. Detect Steam libraries and validate game editions/versions; check required Visual C++ runtimes and other documented prerequisites, using official sources and verified installers. Inventory manual root files and tools, deploy only allowlisted files, back up conflicting files, and run required patchers only when applicable and not already applied. Support dry-run, clear logs without private identifiers, explicit elevation where needed, repeatable execution, and failure recovery. Preserve user saves and existing installations; do not include vanilla game files, credentials, or redistributable third-party binaries in Git. Validate each game on a clean client before publishing scripts as supported. Start with TTW, then extend to the other games.
- Test save sync in both directions, offline play and conflict recovery. Record results in the guide and roadmap before expanding to Oblivion, Fallout 4 or Skyrim.

### Syncthing topology (proposed)

- Evaluate a full mesh of trusted personal devices, retaining the server as an always-online peer rather than a required hub.
- Compare direct pairing and introducer functionality; preserve intended private network access.
- Test synchronization with the server offline, conflict handling and reconnection. Keep SMB for on-demand bulk storage.
- Synchronization and versioning are not substitutes for independent backups.

### Independent backups (planned)

- Prefer stationary external HDDs for capacity and cost; final hardware and capacity remain open.
- Evaluate Restic for encrypted, versioned backups of SMB data, Syncthing data and server configuration.
- Establish a local backup and an independently maintained disconnected/off-site backup. Decide rotation and retention based on acceptable data loss and cost.
- Verify mount identity before writing, report failures, check repository integrity and perform actual restores.
- Use disposable test data first. Migrate important cloud-hosted files only after redundancy, offline backup and recovery tests pass; retain the cloud copy until verified.

### Reproducible installer and disaster recovery (planned)

- Build a modular, idempotent Debian installer with fresh-install and restore modes; keep services optional beyond the Tailscale-based core.
- Separate public installation logic/templates from encrypted private configuration and application state.
- Inventory packages, service settings, permissions, databases, identity material, timers and data; use application-consistent backup methods.
- Detect replacement hardware rather than blindly restoring device-specific networking or disk settings. Reauthenticate Tailscale securely as appropriate.
- Create an off-site recovery kit with encrypted backups, installer snapshot, documentation, recovery tools, checksums and a dated manifest. Keep recovery credentials independently accessible and separate from the drive.
- Test recovery on a blank isolated VM or replacement hardware, without modifying the production server or duplicating live device identities.
- Each module should have installation, configuration, backup and recovery documentation, plus verification criteria.

### Guest Services Gateway (proposed, unverified)

- Host a bookmarkable, mobile-friendly HTTPS portal on the always-on home server. Use Tailscale exclusively, with a Tailscale-provided hostname and HTTPS where supported. Target $0/month in new subscriptions or hosting fees. Keep the portal and all services private: no VPS, purchased domain, public listener, Tailscale Funnel or router port forwarding.
- Share only the portal host and, as needed, the compute host with individual external Tailscale users. Guests sign in on their own devices, accept the relevant device shares and bookmark the portal. Restrict grants to the portal HTTPS port and each guest's authorized media and game ports and protocols. Keep UpSnap, SSH, storage, other tailnet devices, LAN routes and exit-node access outside the guest grants. Check for broader rules that could also grant access.
- Offer Movies/TV, Music and Games, with per-service status and a simple start action where authorized. Use either individual local portal accounts or verified Tailscale identity. For the latter, test Tailscale Serve with an external share recipient, accept identity headers only through the trusted Serve proxy, isolate the backend from direct access and reject missing or unauthorized identities. Enforce authorization on the server for each action. Discord is unnecessary. Give guests separate non-admin Jellyfin accounts with appropriate library access. [Tailscale Serve identity headers](https://tailscale.com/docs/features/tailscale-serve)
- After a service is ready, open Jellyfin or provide the private connection details for the game client. Clients connect directly to the service on the compute host over Tailscale. The always-on portal handles login, wake requests and status. Tailscale may relay the service connection when peer-to-peer connectivity is unavailable.
- Treat the free Personal plan as a cost target. External device sharing is distinct from tailnet membership. Check current plan terms, device and sharing limits, and the intended guest count before rollout. Do not infer a guest cap from the member limit or assume unlimited shares. [Device sharing](https://tailscale.com/docs/features/sharing) · [Tailscale pricing](https://tailscale.com/pricing)
- Test the actual TV and streaming devices with both Tailscale and a compatible Jellyfin client, including private hostname resolution and playback from a guest tailnet. Start with supported Apple TV or Android TV/Google TV hardware. For unsupported TVs, evaluate a compatible streaming device or HDMI from a Tailscale-connected device. The guest can wake the host from a phone if the TV has no usable browser. [Apple TV setup](https://tailscale.com/docs/install/appletv) · [Android setup](https://tailscale.com/docs/install/android)

### On-Demand Compute (proposed, unverified)

- Keep the portal online while the higher-performance media/game host is off or asleep. An authorized start request prompts the always-on server to send Wake-on-LAN locally. Keep the wake mechanism and UpSnap admin interface private. Limit the action to the designated host and coalesce repeated requests during startup.
- Check host reachability and the selected service's readiness separately. Show offline, starting, ready or timed-out status and allow a controlled retry. Publish the service link or connection details once the service is ready. Verify wake from the intended power states and that Tailscale and the required services come up unattended.
- Monitor active Jellyfin playback, connected players and any maintenance hold. After a configurable period with all services idle, save game state and shut down gracefully. Cancel pending shutdown if activity resumes. Keep the host running when activity data is missing or unknown.
- [ ] Test from an authorized external account and confirm that an unshared or revoked guest cannot reach the portal, wake the host or connect to the services. Confirm allowed guests cannot reach admin interfaces, unrelated ports, other devices or the home LAN.
- [ ] Test wake, service readiness, direct media playback and game connections, repeated requests, startup timeout and recovery. Verify that active sessions keep the host up, returning activity cancels pending shutdown and a fully idle host shuts down cleanly and can be woken again. Record sanitized results only.

## Search visibility

- [x] Check the public GitHub About fields, documentation homepage, canonical URL, sitemap and crawler rules.
- [ ] Publish the README and MkDocs metadata updates, then check the deployed titles, descriptions, canonical URLs and sitemap.
- [ ] Verify the GitHub Pages URL-prefix property in Google Search Console with an owner account and submit `sitemap.xml`.
- [ ] Inspect the homepage and key setup guides in Search Console. Track indexing, search impressions and clicks as data becomes available.
- Keep repository topics and public summaries aligned with the [verification roadmap](roadmap.md).

## Working ideas

Exploratory concepts to revisit after the core reliability and backup milestones; designs and implementation order are not finalized.

- Improve wired connectivity and evaluate hardware upgrades when justified.
- Explore a separate higher-performance host for media and game services; keep the lightweight base independent.
- Expand client support and automate verified installation and recovery checks.
- **Optional Proton VPN privacy gateway (proposed, untested).** Let authorized devices opt in to a Tailscale exit node that sends their public internet traffic through Proton VPN while preserving their existing tailnet permissions.
  - Prefer a separate exit node on a dedicated VM or host so the experiment is isolated from the home server and its current exit node. Start with a [WireGuard configuration from Proton VPN's Free plan](https://protonvpn.com/support/wireguard-configurations).
  - Verify that public IPv4 egress uses Proton and that public DNS queries stay inside the tunnel while authorized tailnet name resolution still works. Verify that public IPv6 goes through Proton or is blocked. Check for DNS and IPv6 leaks from a client.
  - Require a fail-closed kill switch that blocks forwarded internet traffic, including DNS, whenever the Proton tunnel is unavailable. Test startup, tunnel loss, reboot and reconnection for fallback to the home WAN.
  - Test with a separate authorized external account. Confirm internet access through Proton and verify that the account cannot reach the gateway's local services, the home server, other tailnet devices or the home LAN.
  - Compare throughput, latency and gateway CPU use against the existing exit node. Record only sanitized results. Keep credentials, WireGuard private keys, live configurations, private network identifiers and personally identifiable information out of Git and shared test artifacts.

## Working conventions

- Prefer the simplest reliable solution and existing capabilities before adding services.
- Read this page and the verified documentation at the start of project work; update this page as decisions, experiments and priorities change.
- Distinguish proposed, in-progress, user-reported and independently verified results. Move completed work into the relevant module documentation and update the roadmap.
- Never publish personal addresses, private network identifiers, credentials, keys, actual private configurations or personal data. Keep private state in encrypted backups, not Git.
