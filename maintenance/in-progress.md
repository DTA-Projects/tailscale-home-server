# In progress / ideas

Living project worklog and planning context. Last updated: 2026-12-04.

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

## Later ideas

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
