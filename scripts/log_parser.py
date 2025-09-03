
#!/usr/bin/env python3
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/syslog"

with open(path, errors="ignore") as f:
    for line in f:
        if "ERROR" in line or "Error" in line:
            print(line.strip())
