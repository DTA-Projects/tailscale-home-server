"""Use synthetic fragments so tests can pass the same check as the docs."""
import unittest
from check_privacy import findings


class PrivacyTests(unittest.TestCase):
    def test_sensitive_examples(self):
        cases = [
            ("network address", "https://100." + "75.12.34:80/"),
            ("network address", "192." + "168.0.4/24"),
            ("network address", "[fd00:" + ":1234]:80"),
            ("network address", "2600:" + "abcd:0:1:2:3:4:5"),
            ("MAC address", "ab:" * 5 + "cd"),
            ("tailnet hostname", "sample." + "ts.net"),
            ("email address", "person@" + "sample.invalid"),
            ("Syncthing device ID", "ABCDEFG-" * 7 + "ABCDEFG"),
            ("access token", "tskey-" + "x" * 30),
            ("access token", "github_pat_" + "x" * 40),
            ("private key", "-----BEGIN " + "OPENSSH PRIVATE KEY-----"),
            ("local user path", "C:/Users/" + "sample/Desktop"),
            ("credential assignment", "password=" + "dummy-secret"),
            ("URL credentials", "https://" + "user:pass@" + "sample.invalid"),
        ]
        for category, value in cases:
            with self.subTest(category=category):
                self.assertIn(category, set(findings(value)))

    def test_public_examples(self):
        for value in ("APT::Periodic::Update", "Unattended-Upgrade::Automatic-Reboot",
                      "person@example.org", "192.0.2.1", "2001:db8::1", "127.0.0.1",
                      "100.64.0.0/10", "fd7a:115c:a1e0::/48", "SERVER_TAILSCALE_IP"):
            self.assertFalse(list(findings(value)))


if __name__ == "__main__":
    unittest.main()
