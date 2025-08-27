#!/usr/bin/env python3
#
# This script is a repo post-sync hook to automatically build the Coda_Assistant APK.
# It is the Python equivalent of the original shell script.
#

import os
import sys
import subprocess


# --- Configuration ---
# The directory of the Android app, relative to the repo root.
ASSISTANT_DIR = "vendor/Coda_Assistant"

def run_command(cmd, cwd=None):
    """Helper function to run a shell command and handle errors."""
    print(f"[IVI HOOK] Running command: {' '.join(cmd)}")
    try:
        subprocess.run(cmd, check=True, cwd=cwd)
    except FileNotFoundError:
        print(f"[IVI HOOK] ERROR: Command not found: {cmd[0]}", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"[IVI HOOK] ERROR: Command failed with exit code {e.returncode}", file=sys.stderr)
        sys.exit(e.returncode)

def main(**kwargs):
    """
    Main function executed by the repo hook system.
    The **kwargs catches arguments passed by repo (like 'repo_topdir').
    """
    print("--- [IVI HOOK] Starting post-sync hook: Build Coda_Assistant APK (Python) ---")

    # The script runs from the root of the repo, so os.getcwd() is the top directory.
    top_dir = os.getcwd()
    app_path = os.path.join(top_dir, ASSISTANT_DIR)

    # 1. Check if the Coda_Assistant directory exists.
    if not os.path.isdir(app_path):
        print(f"[IVI HOOK] Error: Directory '{ASSISTANT_DIR}' not found. Skipping build.", file=sys.stderr)
        sys.exit(1)

    print(f"[IVI HOOK] Found app directory at: {app_path}")

    # 2. Check for the gradlew executable inside the app directory.
    gradlew_path = os.path.join(app_path, "gradlew")
    if not os.path.isfile(gradlew_path):
        print(f"[IVI HOOK] Error: './gradlew' not found in '{ASSISTANT_DIR}'. Cannot build.", file=sys.stderr)
        sys.exit(1)

    # 3. Ensure the gradlew script is executable (equivalent to 'chmod +x').
    print("[IVI HOOK] Ensuring gradlew is executable...")
    os.chmod(gradlew_path, 0o755) # 0o755 is rwxr-xr-x

    # 4. Run the build command.
    # The command must be run from within the app's directory.
    print("[IVI HOOK] Building the APK (debug)...")
    run_command([gradlew_path, "assembleDebug"], cwd=app_path)

    print("[IVI HOOK] Build command finished.")
    print("--- [IVI HOOK] Coda_Assistant APK build hook complete. ---")

if __name__ == "__main__":
    # This allows the script to be run directly for testing purposes.
    main()
