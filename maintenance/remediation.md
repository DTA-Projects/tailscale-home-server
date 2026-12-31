# Toshiba remediation plan

Proposed after the December 22, 2026 [host audit](roadmap.md#december-22-host-baseline). No remediation has been applied. Use the [change runbook](development.md) for each task. Keep logs, credentials and recovery copies private.

**First session.** Check existing copies first. For each data set, record where the newest copy lives, whether it survives server loss and how much recent work could be lost. Restore a sample outside the sync tree. Choose additional storage only for uncovered needs. If a UPS is available, record its model, communication method and expected load privately. Leave AC connected. If hardware is unavailable, work on alert delivery and the compute host preflight while retaining existing copies.

## 1. Prove independent recovery

The archive, recycle bin, synchronized files and version history all depend on one disk. A replacement server needs its own way to recover these files.

- [ ] Check that the destination is independent, has enough capacity and cannot be erased through ordinary client access. Make a missing mount stop the job before it writes to the system disk.
- [ ] Pilot [encrypted backups](../docs/module-07-backups.md) with Restic. Keep the recovery password accessible separately. Restore a disposable directory from a second environment into an empty location. Compare contents, ownership and permissions.
- [ ] Expand to both storage roots including hidden history, selected configuration and consistent service state. Test restoration of representative files and one service with the original server unavailable. Keep restored service identities offline until a deliberate cutover.
- [ ] Schedule backups and integrity checks. Verify failure notification and agree on retention before approving any pruning.

**Stop and recover.** If the mount, credentials or comparison fails, suspend the new job. Keep originals and all snapshots intact. Investigate before moving data or changing service accounts.

## 2. Establish power protection

The battery reported critical capacity while AC was present. Assume no runtime. The existing timer checks every five seconds and waits 60 seconds before requesting shutdown. It cannot bridge an immediate power loss.

- [ ] Decide whether manual restart is acceptable. If it is, prioritize a clean shutdown and [post-outage checks](disaster-recovery.md#unexpected-power-loss) over automatic wake. Document how to reach the console if the exit node is down.
- [ ] Confirm UPS support and measure combined load. Include network equipment required for shutdown coordination. Check available runtime against detection time, grace period, the slowest shutdown and a safety margin.
- [ ] Prefer Network UPS Tools for a compatible shared UPS. Start with status reporting and a notification test. If using a working laptop battery instead, verify power events and a fallback check. Choose one shutdown controller per host.
- [ ] After step 1, arrange local access, pause transfers and avoid disk tests. Test cancellation first, then controlled shutdown and startup. Verify the owner can reconnect to both servers. Record any manual startup step. A scheduled RTC wake does not establish AC recovery.
- [ ] Compare journal retention across a full day. Keep outage, restoration and error messages. The audit found routine messages throughout a 1,000-entry sample. CPU savings remain unmeasured.

**Stop and recover.** Save previous units and enablement states before switching. If telemetry fails, restore stable mains power, cancel any pending test shutdown safely and return to the saved configuration. Keep protection marked unverified until the full test passes.

## 3. Make failures visible

This work can start while waiting for storage or a UPS.

- [ ] Check where SMART warnings go. Send a controlled test and confirm receipt away from the server. Add an independent missed-check alert so a stopped host can be detected.
- [ ] Consider weekly short and monthly extended SMART tests. Compare estimated duration with maintenance windows. Check the drive log for completed results after the first scheduled runs.
- [ ] Add failed backup, low space and failed service notifications. Verify a test alert and its recovery message. Check the installed UpSnap release and document rollback before upgrading.

**Stop and recover.** If schedules overlap or alerts flood, revert only the new schedule or notification rule. Preserve existing monitoring.

## 4. Reduce local access and verify retention

- [ ] Check effective access to Syncthing data, version history and UpSnap state. All three directories had mode 0755. Verify parent permissions and ACLs before tightening access. Change one directory at a time.
- [ ] After a verified restore, evaluate a dedicated Syncthing account. Preserve the device identity, configuration, metadata and original unit settings. Verify pairing, a disposable sync in both directions and recovery of a remote edit.
- [ ] Run the [recycle retention check](../docs/module-02-nas-storage.md#recycle-bin-retention) with an old disposable file. Confirm read-only recovery, survival across the next scheduled cleanup and a successful copy back.

**Stop and recover.** If identity changes, permissions fail or unexpected deletions appear, stop the new instance. Restore the saved owner, modes, ACLs and service state. Never run duplicate identities together.

## 5. Verify boundaries before sharing

Keep access owner-only until this work passes. Keep console access and the current session open during any policy change. Save the current policy and firewall privately.

| Test | Required outcome |
| --- | --- |
| Fresh owner connection | Non-root administration and sudo work. Direct root login is denied. |
| Physical LAN without Tailscale | SMB, sync and private dashboards are unreachable over IPv4 and IPv6. |
| Controlled exit-only identity | Internet routing works. Administration, services, other peers and home LAN destinations including global IPv6 remain inaccessible. |
| Planned reboot | Confirm mounts, fresh SSH, exit routing, SMB, sync, wake and alerts from the intended clients. |

Review effective grants and SSH rules first. If any denial fails, revoke test access, restore the previous policy and recheck owner access. Record unavailable IPv6 coverage as untested. Keep future portal access separate from exit-only access.

## Compute host and closeout

Proceed with desktop SSH host-key verification and hardware inspection in parallel. Reuse the Debian base and scoped firewall design. Leave exit forwarding, laptop lid rules and the power timer out of the common configuration. Verify the separate media mount and a disposable transfer after reboot before adding Jellyfin. Leave the original archive intact.

For each completed task, record the date, client, result, rollback outcome and remaining uncertainty in the [roadmap](roadmap.md). Automate verified steps only after rehearsing them on clean hardware.
