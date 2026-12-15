# In progress / ideas

Living project worklog and planning context. Last updated: 2026-12-15.

This page records current priorities, open decisions and experiments. It is not an installation guide or proof that proposed features work. See the [roadmap](roadmap.md) for the verification baseline.

## Active verification

- [ ] Test external exit-node access with a separate authorized account: internet access must work; server services, other tailnet devices and home LAN must remain inaccessible.
- [ ] Complete the second RTC wake/power recovery experiment. Initial scheduled wake after shutdown succeeded in a user-reported test; actual AC-loss recovery is not yet established.
- [ ] Validate power-loss shutdown, cancellation, restoration and service/client reconnection. Document only reproducible results.

## Next development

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

### Portable Mod Instances / Game Mod Library (exploratory, unverified)

- Goal: keep self-contained, portable MO2 instances that can be archived and restored across personal Windows devices without rebuilding mod lists. This is a working idea, not a finalized design or implementation commitment.
- Candidate approach: reuse existing SMB storage over Tailscale for private, on-demand archives of portable Mod Organizer 2 (MO2) installations. Start with Tale of Two Wastelands; extend to classic Oblivion, Fallout 4 and Skyrim as needed. Keep active games and mod installations on local client storage rather than running them over SMB.
- Check NAS capacity before copying. Close games and MO2 before capturing snapshots. Inventory mods, profiles, load order, configuration, overwrite contents, external tool outputs and required game-root modifications; record game versions and dependencies. Treat download archives as optional for space savings. Exclude credentials, tokens and personal data from shared documentation and Git.
- Test restoring a snapshot on a second Windows device with its own legitimate game installation, adjusting absolute paths and reinstalling required root components as needed. Verify launch and gameplay before calling the backup complete. Keep snapshots private and respect mod redistribution terms.
- Add the laptop to the trusted Syncthing mesh with the desktop and always-online server. Use separate per-game save folders, including MO2 profile-specific saves where applicable; identify actual save locations before configuring. Enable versioning on an appropriate peer, test with disposable saves, and avoid concurrent play or switching devices before sync completes. Do not synchronize live MO2 installations wholesale.
- Restrict SMB and save folders to authorized personal devices; no guest access. Include the library and saves in independent backup planning. No new server daemon is required for the initial module.
- Plan an optional PowerShell restoration helper with a shared prerequisite checker and per-game manifests for portable MO2 packages. Detect Steam libraries and validate game editions/versions; check required Visual C++ runtimes and other documented prerequisites, using official sources and verified installers. Inventory manual root files and tools, deploy only allowlisted files, back up conflicting files, and run required patchers only when applicable and not already applied. Support dry-run, clear logs without private identifiers, explicit elevation where needed, repeatable execution, and failure recovery. Preserve user saves and existing installations; do not include vanilla game files, credentials, or redistributable third-party binaries in Git. Validate each game on a clean client before publishing scripts as supported. Start with TTW, then extend to the other games.
- Open design decisions: instance directory layout and package format; local game path portability; which artifacts to archive versus synchronize; snapshot naming, integrity checks and retention; storage capacity and transfer performance; and the scope of any restoration helper. Validate these with one TTW proof of concept before standardizing the module.
- Verification: check capacity, archive TTW, restore to laptop, test save synchronization in both directions and with the server offline, test conflict recovery, then publish sanitized module documentation and roadmap updates.

## Working conventions

- Prefer the simplest reliable solution and existing capabilities before adding services.
- Read this page and the verified documentation at the start of project work; update this page as decisions, experiments and priorities change.
- Distinguish proposed, in-progress, user-reported and independently verified results. Move completed work into the relevant module documentation and update the roadmap.
- Never publish personal addresses, private network identifiers, credentials, keys, actual private configurations or personal data. Keep private state in encrypted backups, not Git.
