# Documentation standards

## Audience and reproducibility

Assume a reader has never administered a Linux server. Every installation chapter must state prerequisites, which device and shell to use, what each command does, how to substitute local values, expected results, verification, and rollback. Use explicit stop points before destructive or remote-access-sensitive changes. Do not assume the reference hardware, disk names, interface names or account names are universal.

## Public repository privacy

Never commit real IP addresses, MAC addresses, account identifiers, device IDs, serial numbers, credentials, tokens, private keys, authentication databases, personal file names or unsanitized logs. Inspect diagrams, screenshots and file metadata too. Use clearly explained placeholders, reserved documentation addresses when examples require addresses, and synthetic examples. Do not publish raw Syncthing state or Samba credential databases. Review content before committing: removing a secret in a later commit does not remove it from Git history.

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
