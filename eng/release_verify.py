"""Check release source shape only. Human/cohort authority belongs to the private controller."""
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def release_version(ref, marker, changelog):
    """Reject main/PR/unauthorized branches and mismatched stable metadata without publishing."""
    match = re.fullmatch(r'refs/heads/releases/v((?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*))', ref)
    if not match:
        raise ValueError('Read-only release verification requires a stable release branch.')
    version = match.group(1)
    lines = [line.strip() for line in marker.splitlines() if line.strip()]
    if lines != ['v' + version] or not re.search(r'^## \[v' + re.escape(version) + r'\]', changelog, re.MULTILINE):
        raise ValueError('Release marker/changelog do not match the selected branch.')
    return version


def main():
    version = release_version(os.environ.get('GITHUB_REF', ''), (ROOT / '.release').read_text(), (ROOT / 'CHANGELOG.md').read_text())
    # This selects only a verification build version, never acceptance or publication.
    environment = dict(os.environ, PUBLIC_VERSION=version)
    for stage in ('restore', 'build', 'test', 'analyzers'):
        subprocess.run([sys.executable, 'eng/verify.py', stage], cwd=ROOT, env=environment, check=True)
    subprocess.run([sys.executable, 'eng/audit.py'], cwd=ROOT, env=environment, check=True)


if __name__ == '__main__':
    main()
