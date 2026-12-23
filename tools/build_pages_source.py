"""Stage only explicitly approved public documentation; never copy the entire repo."""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".pages-source"
PAGES = [
    "README.md", "CONTRIBUTING.md",
    "docs/01-hardware.md", "docs/02-debian-installation.md",
    "docs/03-system-optimization.md", "docs/04-networking.md",
    "docs/05-tailscale.md", "docs/06-firewall.md",
    "docs/07-remote-access.md", "docs/08-base-finish.md",
    "docs/09-module-catalog.md", "docs/module-05-exit-node.md", "docs/module-03-wake-on-lan.md",
    "docs/module-06-power-management.md", "docs/module-01-syncthing.md",
    "docs/module-02-nas-storage.md", "docs/module-07-backups.md",
    "docs/module-08-verification.md", "docs/module-04-remote-streaming.md",
    "docs/portable-mod-instances.md", "docs/portable-mod-restoration.md",
    "clients/windows.md", "clients/android.md",
    "maintenance/quick-reference.md", "maintenance/routine-maintenance.md",
    "maintenance/command-reference.md",
    "maintenance/troubleshooting.md", "maintenance/hardware-migration.md",
    "maintenance/disaster-recovery.md", "maintenance/roadmap.md",
    "maintenance/remediation.md",
    "maintenance/in-progress.md", "maintenance/development.md",
    "configs/README.md",
]
ASSETS = [
    "configs/nftables.conf.example", "configs/smb.conf.example",
    "configs/tailscale-policy.json.example",
    "configs/systemd/upsnap.service.example",
    "configs/systemd/nftables.override.conf",
    "configs/systemd/smbd.override.conf",
    "configs/systemd/power-loss-check.service",
    "configs/systemd/power-loss-check.timer",
    "scripts/power-loss-check.sh.example",
]

def convert_callouts(text):
    """Translate GitHub alert syntax into Material admonitions outside code fences."""
    lines = text.splitlines()
    result = []
    fence = None
    i = 0
    while i < len(lines):
        line = lines[i]
        marker = re.match(r"^\s*(```+|~~~+)", line)
        if marker:
            if fence is None:
                fence = marker.group(1)
            elif marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence):
                fence = None
            result.append(line)
            i += 1
            continue
        alert = re.fullmatch(r">\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*", line)
        if alert and fence is None:
            kind = {"NOTE":"note","TIP":"tip","IMPORTANT":"important",
                    "WARNING":"warning","CAUTION":"danger"}[alert.group(1)]
            result.append(f"!!! {kind}")
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                result.append("    " + re.sub(r"^> ?", "", lines[i]))
                i += 1
            result.append("")
            continue
        result.append(line)
        i += 1
    return "\n".join(result) + "\n"

def main():
    if DEST.is_symlink():
        raise RuntimeError("Refusing symlink staging directory")
    if DEST.exists():
        shutil.rmtree(DEST)
    for name in PAGES:
        source = ROOT / name
        target = DEST / ("index.md" if name == "README.md" else name)
        target.parent.mkdir(parents=True, exist_ok=True)
        text = source.read_text(encoding="utf-8")
        # Only root README links change; configs/README.md remains a separate page.
        text = re.sub(r"(\]\()(?:\.\./)+README\.md(?=[)#])",
                      lambda m: m.group(0).replace("README.md", "index.md"), text)
        if name == "README.md":
            text = re.sub(r"^\*\*\[Read the documentation website[^\n]+\n\n", "", text, count=1, flags=re.MULTILINE)
        target.write_text(convert_callouts(text), encoding="utf-8")
    for name in ASSETS:
        target = DEST / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    style = DEST / "stylesheets/extra.css"
    style.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "website/stylesheets/extra.css", style)
    verification = ROOT / "website/googlea4f3fa119a576b94.html"
    shutil.copyfile(verification, DEST / verification.name)
    print(f"Staged {len(PAGES)} pages and {len(ASSETS)} public examples.")

if __name__ == "__main__":
    main()
