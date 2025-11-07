#!/usr/bin/env python3
import sys
import subprocess
import datetime

def run_nmap(target):
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    base = f"nmap_{target}_{ts}"
    cmd = ["nmap", "-sC", "-sV", "-oA", base, target]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: nmap-wrapper.py <target>")
        sys.exit(1)
    run_nmap(sys.argv[1])
