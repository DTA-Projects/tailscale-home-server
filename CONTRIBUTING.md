# Documentation standards

Start with the [development workflow](maintenance/development.md) when planning a change. Use the [runbook template](maintenance/development.md#copy-this-runbook) to capture the checks, rollback and remaining work.

## Audience and reproducibility

Assume a reader has never administered a Linux server. Every installation chapter must state prerequisites, which device and shell to use, what each command does, how to substitute local values, expected results, verification, and rollback. Use explicit stop points before destructive or remote-access-sensitive changes. Do not assume the reference hardware, disk names, interface names or account names are universal.

## Public repository privacy

Never commit real IP addresses, MAC addresses, account identifiers, device IDs, serial numbers, credentials, tokens, private keys, authentication databases, personal file names or unsanitized logs. Inspect diagrams, screenshots and file metadata too. Use clearly explained placeholders, reserved documentation addresses when examples require addresses, and synthetic examples. Do not publish raw Syncthing state or Samba credential databases. Review content before committing: removing a secret in a later commit does not remove it from Git history.

## Automatic privacy check

Run `python3 tools/check_privacy.py` from the repository root after staging changes. On Windows use `python` if needed. This reads the entire Git index, including staged versions of files with additional unstaged edits. A clean check exits with zero.

To check every normal commit in an Ubuntu clone, review the hook and run `git config --local core.hooksPath .githooks`. First check `git config --get core.hooksPath` and any existing hooks. If you already have a hook setup, add the Python command to your existing pre-commit hook instead. To undo a new local setting, run `git config --local --unset core.hooksPath`. Configure each clone separately.

GitHub Actions checks the tracked snapshot on branch pushes and pull requests. A failed check stops the Pages build. Actions runs after GitHub receives the commit, so a public push may already disclose a value. Rotate exposed credentials promptly even if a later commit removes them.

Diagnostics give a one-based file number, line and category without quoting sensitive content. In Ubuntu, use `git ls-files | cat -n` locally to find the file. Replace private values with placeholders and stage the fix. The rules flag network addresses, MACs, tailnet names, device IDs, email addresses, common credential formats and user paths. They permit reserved documentation ranges, the documented resolver addresses and shared network prefixes. Unsupported binary content requires review and blocks publication.

Review names, identifying details and commit metadata manually. The check covers the staged snapshot only. It cannot detect every secret, inspect older revisions or enforce local hooks on other computers. Run `python3 tools/test_privacy.py` after changing a rule.

## Evidence and change control

- **Verified:** successfully tested on the reference implementation, with scope stated.
- **Configured:** installed or configured, but testing remains incomplete.
- **Planned:** not yet implemented.

Do not turn inferred settings into verified facts. Compare documented configurations against the live server before publication. Record platform and version constraints. Prefer small, component-specific commits. Test configuration syntax before service changes and preserve a safe recovery path for firewall changes. No automatic installer until the manual process is reproducible.

## Chapter format

1. Purpose and prerequisites
2. Installation and configuration (with device/shell labels)
3. Explanation of important settings
4. Verification and expected output
5. Troubleshooting and rollback
6. Security limitations and migration considerations
