
#!/usr/bin/env python3
"""
Qmit System Inspector
A lightweight cross-platform system information tool.
"""

import os
import sys
import platform
import shutil
from pathlib import Path


def get_system_info():
    """Collect basic system information."""

    home = Path.home()
    disk = shutil.disk_usage(home)

    info = {
        "Operating System": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.machine(),
        "Hostname": platform.node(),
        "Python Version": platform.python_version(),
        "CPU Cores": os.cpu_count(),
        "Home Directory": str(home),
        "Disk Total": f"{disk.total / (1024**3):.2f} GB",
        "Disk Used": f"{disk.used / (1024**3):.2f} GB",
        "Disk Free": f"{disk.free / (1024**3):.2f} GB",
    }

    return info


def main():
    print("=" * 45)
    print("          QMIT SYSTEM INSPECTOR")
    print("=" * 45)

    info = get_system_info()

    for key, value in info.items():
        print(f"{key:<20}: {value}")

    print("=" * 45)
    print("System inspection completed successfully.")


if __name__ == "__main__":
    main()

