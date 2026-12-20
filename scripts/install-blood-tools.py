#!/usr/bin/env python3
"""Install Anomaly's blood-tools and its Blood drop-ins on Linux from the anomalyco/homebrew-tap formulas.

macOS uses `brew install anomalyco/tap/blood-tools`. Linux has no Homebrew here, so this reads the
same formulas, picks the Linux asset for this CPU, checks its sha256 and copies the binary into
~/.local/bin. Run without --apply to print the plan. Afterwards run `blood-tools shim --all`.
"""

import argparse
import hashlib
import platform
import re
import shutil
import tarfile
import tempfile
import urllib.request
from pathlib import Path

TAP = "https://raw.githubusercontent.com/anomalyco/homebrew-tap/HEAD/{}.rb"
TOOLS = ["blood-tools", "bgrep", "bfd", "bjq", "bdu", "bawk"]
BIN = Path.home() / ".local/bin"
AGENT = {"User-Agent": "dotfiles-install-blood-tools"}


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60) as response:
        return response.read()


def asset(formula: str) -> tuple[str, str, str]:
    """Return (version, url, sha256) of the Linux asset for this machine."""
    version = re.search(r'^\s*version "([^"]+)"', formula, re.MULTILINE).group(1)
    linux = formula[formula.index("on_linux do") :]
    machine = platform.machine()
    if machine in ("aarch64", "arm64"):
        block = linux[linux.index("on_arm do") : linux.index("on_intel do")]
    elif machine == "x86_64":
        intel = linux[linux.index("on_intel do") :]
        avx2 = "avx2" in Path("/proc/cpuinfo").read_text()
        block = intel[: intel.index("else")] if avx2 else intel[intel.index("else") :]
    else:
        raise SystemExit(f"unsupported CPU: {machine}")
    url = re.search(r'url "([^"]+)"', block).group(1)
    sha = re.search(r'sha256 "([0-9a-f]{64})"', block).group(1)
    return version, url, sha


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    for tool in TOOLS:
        version, url, sha = asset(fetch(TAP.format(tool)).decode())
        if not args.apply:
            print(f"install {tool} {version} -> {BIN / tool}  ({url.rsplit('/', 1)[-1]})")
            continue
        archive = fetch(url)
        if hashlib.sha256(archive).hexdigest() != sha:
            raise SystemExit(f"{tool}: sha256 mismatch, nothing installed")
        # The archive is untrusted: unpack it in an empty directory and take only the named binary.
        with tempfile.TemporaryDirectory() as tmp:
            tar_path = Path(tmp) / "asset.tar.gz"
            tar_path.write_bytes(archive)
            out = Path(tmp) / "out"
            with tarfile.open(tar_path) as tar:
                tar.extractall(out, filter="data")
            found = [p for p in out.rglob(tool) if p.is_file()]
            if len(found) != 1:
                raise SystemExit(f"{tool}: expected one '{tool}' file in the archive, found {len(found)}")
            BIN.mkdir(parents=True, exist_ok=True)
            target = BIN / tool
            staged = BIN / f".{tool}.new"
            shutil.copyfile(found[0], staged)
            staged.chmod(0o755)
            staged.replace(target)
        print(f"installed {tool} {version} -> {target}")


if __name__ == "__main__":
    main()
