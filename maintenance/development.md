# Development principles and server runbooks

Before changing a working server, write down one thing you want to be able to do when you finish. For example, “From my laptop, I can copy a file to the new share over Tailscale and read it back after the server restarts.” That gives you a test and a place to stop. Jellyfin can wait until the file transfer works.

If you're installing your first server, follow the [base installation](../README.md#base-installation). Use this page when adding a service, changing a working setup or preparing to replace hardware. A runbook is the short procedure you can follow again on another machine.

## Principles

- **Start with what works.** Read the [roadmap](roadmap.md), [open work](in-progress.md) and relevant guide. Check the live machine before changing it. A difference may be an intentional local choice, a stale instruction or a fault.
- **Reuse decisions.** Keep the common Debian setup separate from optional services. Revisit a choice when hardware, security, maintenance or a failed test gives you a reason. Record that reason so the next person can pick up where you stopped.
- **Keep changes small.** Group related checks and commands. Give each change one person or process responsible for applying it. Research and documentation can proceed in parallel.
- **Keep local details local.** Discover disks, interfaces, accounts and mount points on each host. Use placeholders in shared instructions. Keep credentials, private configuration and raw diagnostics outside Git.
- **Make recovery practical.** Know how to get back in and what to restore before applying a change. Keep an independent copy of important data before moving it.

## Run one change

1. **Inspect.** Collect the relevant read-only checks together. Compare the expected and observed settings. If the goal already passes, record the result and skip the installation.
2. **Decide.** Choose the smallest change that meets the goal. Record what stays untouched, who needs access and what would make you stop. Put unrelated ideas in the backlog.
3. **Prepare.** Identify the device, shell and privileges for each step. Save the previous settings privately. Write down the rollback steps and how to confirm recovery.
4. **Apply.** Run related steps together and stop at the first unexpected result. Check configuration syntax before restarting a service. Keep disk changes, access restrictions and publishing separate from routine commands.
5. **Verify.** Test from the client that will actually use the service. Check what should be denied too. When startup matters, repeat the test after a planned reboot. See [base checks](../docs/08-base-finish.md) and [module checks](../docs/module-08-verification.md).
6. **Record.** Save the result, environment, remaining uncertainty and next action. If a check fails, undo the affected change when necessary, confirm the previous behavior and investigate that failure before continuing.

> [!WARNING]
> Before changing SSH or firewall rules, keep the existing session open and arrange console access or a tested rollback. Open a second connection through the intended route before removing the old one. Stop before formatting a disk or replacing data until the owner confirms the target and recovery copy.

## Copy this runbook

Keep the working copy private. Link to existing commands when they already cover the procedure. For a small change, a line per item is enough.

```text
Goal and stopping point:
Target host role, OS, device, shell and privileges:
Guide and prerequisites:
Read-only checks and expected state:
Observed differences:
Decision, reason and scope:
Recovery copy and rollback steps:
Stop points requiring owner approval:
Steps to apply in order:
Client test and expected result:
Denied access test, if applicable:
Restart or reboot check, if applicable:
Actual result, date and who tested it:
Remaining work and next safe step:
```

## Example – add storage to a second server

This is a proposed test plan. Use the [Samba guide](../docs/module-02-nas-storage.md) for the commands.

| Stage | What to do |
| --- | --- |
| Inspect | Confirm the intended filesystem is mounted, has space and will mount again at boot. A directory can still exist when its disk is missing. Writing there could fill the system disk. |
| Decide | Add one private share for an authorized user. Leave the original server and its archive untouched. |
| Apply | Save the previous configuration. Follow the guide for the new share and validate the configuration before reloading Samba. |
| Verify | From an authorized client, copy a disposable file over Tailscale, read it back and compare its contents. Confirm a direct LAN connection to the server's LAN address is blocked if the share is tailnet-only. |
| Restart | After a planned reboot, check the mount first, reconnect from the client and read the same file. |
| Recover | If the new share fails, restore the previous configuration, validate it, reload Samba and retest existing shares. Preserve any files already written. |

If the copy passes but the reboot test is pending, record exactly that. Another person can resume at the mount check without repeating the installation.

## Turn a working setup into a repeatable build

Separate the common base from the services each host needs. An always-on laptop might provide wake and network services while a compute host handles media and games. A replacement laptop should inherit its role, with fresh checks for network interfaces, storage, lid behavior and power recovery.

1. Repeat the manual procedure on a clean test system or spare hardware. Record any steps that depended on the original machine.
2. Once a procedure is repeatable, consider an Ansible role for that component. Keep the manual path available. Run the automation twice and investigate unexpected changes on the second run.
3. Test restoration separately. A successful package installation says nothing about whether files, permissions and service state survived. Follow the [migration guide](hardware-migration.md) and keep the original machine available for rollback. Avoid running duplicate identities or competing writers during cutover.

Ansible profiles and a full replacement build are planned. Track installation, reboot, restore and migration results separately.

## Share the results

For your own server, keep a private runbook with your local values. For a project contribution, put pending decisions in [open work](in-progress.md), tested steps in the relevant guide and the scope of each result in the [roadmap](roadmap.md). Mark work as planned, configured or verified using the [documentation standards](../CONTRIBUTING.md#evidence-and-change-control). Identify user-reported results and list any checks still pending.

Before publishing, review the staged changes, filenames, commit message and author details. Run the [privacy check](../CONTRIBUTING.md#automatic-privacy-check) and obtain the repository owner's approval for publication.
