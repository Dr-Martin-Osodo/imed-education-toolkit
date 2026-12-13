"""Limited, reproducible tracked-history secret pattern check; not exhaustive."""
import re
import subprocess
import sys

patterns = [
    re.compile(rb"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(rb"github_pat_[A-Za-z0-9_]{30,}"),
    re.compile(rb"AKIA[A-Z0-9]{16}"),
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(rb"sk-[A-Za-z0-9_-]{30,}"),
]
objects = subprocess.check_output(["git", "rev-list", "--objects", "--all"]).splitlines()
count = 0
findings = []
for line in objects:
    oid = line.split(b" ", 1)[0].decode("ascii")
    if subprocess.check_output(["git", "cat-file", "-t", oid]).strip() != b"blob":
        continue
    data = subprocess.check_output(["git", "cat-file", "blob", oid])
    count += 1
    if any(p.search(data) for p in patterns):
        findings.append(oid)
print(f"Scanned {count} reachable blobs; {len(findings)} pattern matches")
for oid in findings:
    print("Review blob", oid)
sys.exit(bool(findings))
