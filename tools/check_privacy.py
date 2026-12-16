"""Check staged content without printing matching values. Run from the repo root."""
import ipaddress
import re
import subprocess
import sys
from pathlib import PurePosixPath

# Exact public resolver addresses and Tailscale network prefixes used in the guide.
PUBLIC = {"9.9.9.9", "149.112.112.112", "2620:fe::fe", "2620:fe::9"}
PREFIXES = {"100.64.0.0/10", "fd7a:115c:a1e0::/48"}
EXAMPLES = tuple(map(ipaddress.ip_network, (
    "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "2001:db8::/32"
)))
IP = re.compile(
    r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d)(?:/\d+)?"
    r"|(?<![\w:])(?:[\da-f]{0,4}:){2,7}[\da-f]{0,4}(?![\w:])(?:/\d+)?", re.I
)
EMAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
RULES = {
    "MAC address": r"\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b",
    "tailnet hostname": r"\b[\w.-]+\.ts\.net\b",
    "Syncthing device ID": r"\b(?:[a-z2-7]{7}-){7}[a-z2-7]{7}\b",
    "private key": r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----",
    "public key material": r"\b(?:ssh-(?:ed25519|rsa)|ecdsa-sha2-\S+)\s+[a-z0-9+/]{24,}",
    "access token": r"(?:tskey-|github_pat_|gh[pousr]_|glpat-|xox[baprs]-|sk-|AKIA|ASIA|AIza)[\w-]{12,}",
    "device key": r"\b(?:nodekey|machinekey|privkey|discokey):[a-f0-9]{32,}",
    "URL credentials": r"\w+://[^\s/@]+:[^\s/@]+@",
    "local user path": r"(?:[a-z]:[\\/]+Users[\\/]+|/home/)[a-z0-9][\w.-]*",
    "credential assignment": (
        r"""(?<![\w-])(?:password|passwd|token|secret|api[_-]?key|auth[_-]?key|"""
        r"""client[_-]?secret|private[_-]?key|serial[_-]?number)["']?\s*[:=]\s*"""
        r"""["']?(?!REDACTED\b|EXAMPLE\b|YOUR_|PLACEHOLDER\b)[a-z0-9+/_.-][^\s"',;}]{3,}"""
    ),
}
PATTERNS = {label: re.compile(pattern, re.I) for label, pattern in RULES.items()}


def findings(line):
    for match in IP.finditer(line):
        raw = match.group()
        try:
            addr = ipaddress.ip_address(raw.split("/")[0])
        except ValueError:
            continue
        if raw in PREFIXES or str(addr) in PUBLIC or addr.is_loopback or addr.is_unspecified:
            continue
        if not any(addr in network for network in EXAMPLES):
            yield "network address"
    for match in EMAIL.finditer(line):
        if match[1].lower() not in {"users.noreply.github.com", "example.org",
                                    "example.net", "example.com", "example.invalid"}:
            yield "email address"
    for label, pattern in PATTERNS.items():
        if pattern.search(line):
            yield label


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def check():
    entries = git("ls-files", "--stage", "-z").split(b"\0")
    if len(entries) < 2:
        raise ValueError("empty index")
    failures = 0
    for index, entry in enumerate(entries[:-1], 1):
        info, name = entry.split(b"\t", 1)
        mode, oid, stage = info.split()
        path = PurePosixPath(name.decode("utf-8"))
        if stage != b"0" or mode not in (b"100644", b"100755"):
            print(f"Entry {index}: unsupported or unmerged file")
            failures += 1
            continue
        if (list(findings(str(path))) or (path.name.startswith(".env.") and path.name != ".env.example") or path.name.lower() in
                {".env", "id_rsa", "id_ed25519", "accounts.json", "tailscaled.state"}
                or path.suffix.lower() in {".key", ".pem", ".pfx", ".p12", ".log"}):
            print(f"Entry {index}: sensitive filename")
            failures += 1
            continue
        raw = git("cat-file", "blob", oid.decode("ascii"))
        try:
            content = raw.decode("utf-8-sig")
            if "\0" in content or content.startswith("version https://git-lfs.github.com/spec/"):
                raise ValueError
        except ValueError:
            print(f"Entry {index}: binary, LFS pointer or non-UTF-8 content requires review")
            failures += 1
            continue
        for number, line in enumerate(content.splitlines(), 1):
            for label in sorted(set(findings(line))):
                print(f"Entry {index}, line {number}: {label}")
                failures += 1
    print(f"Privacy check scanned {len(entries)-1} tracked files. Findings: {failures}")
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(check())
    except (ValueError, OSError, subprocess.CalledProcessError):
        sys.exit("Privacy check could not read the Git index. Check failed.")
