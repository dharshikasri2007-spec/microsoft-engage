"""Verify Python and Git availability for Week 1."""
import platform
import shutil
import subprocess
import sys

print("=== Week 1 Environment Check ===")
print("Python version:", sys.version.split()[0])
print("Operating system:", platform.platform())

git_path = shutil.which("git")
if git_path:
    try:
        result = subprocess.run([git_path, "--version"], capture_output=True, text=True, check=True)
        print("Git:", result.stdout.strip())
        print("Git status: AVAILABLE")
    except (subprocess.CalledProcessError, OSError) as exc:
        print("Git was found but could not be executed:", exc)
else:
    print("Git status: NOT FOUND — install Git and reopen the terminal.")

print("IDE check: Open this file in your chosen IDE and run it from the integrated terminal.")
