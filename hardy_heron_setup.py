#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Hardy Heron Launch Companion
----------------------------
A setup script for Ubuntu 8.04 LTS.
This script automates the installation of essential developer tools
and some popular applications.
"""

import os
import sys
import subprocess

PACKAGES_TO_INSTALL = [
    "build-essential",
    "python-dev",
    "git-core",
    "subversion",
    "firefox",
    "gimp",
    "scite",
    "vim",
    "compizconfig-settings-manager",
]


def check_ubuntu_version():
    """Checks if the OS is Ubuntu 8.04."""
    try:
        with open("/etc/lsb-release", "r") as f:
            release_info = f.read()
        if (
            "DISTRIB_RELEASE=8.04" in release_info
            and "DISTRIB_ID=Ubuntu" in release_info
        ):
            print("[+] Ubuntu 8.04 'Hardy Heron' detected. Excellent!")
            return True
        else:
            print("[!] Warning: This script was designed for Ubuntu 8.04.")
            print("    It might not work correctly on your current OS.")
            return False
    except IOError:
        print("[!] Warning: Could not detect OS version. Proceed with caution.")
        return False


def run_command(command):
    """Runs a shell command and streams its output."""
    process = subprocess.Popen(
        command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=True
    )
    while True:
        output = process.stdout.readline()
        if output == b"" and process.poll() is not None:
            break
        if output:
            print(output.strip().decode("utf-8"))
    rc = process.poll()
    return rc


def main():
    """Main execution of the script."""
    print("==============================================")
    print("===   Hardy Heron Launch Companion Setup   ===")
    print("==============================================")
    print("This script will install a selection of developer tools and applications.")
    print("It requires administrative privileges (sudo) to run.\n")

    check_ubuntu_version()

    try:
        confirm = raw_input("Do you wish to continue with the installation? (y/n): ")
    except NameError:
        confirm = input("Do you wish to continue with the installation? (y/n): ")

    if confirm.lower() != "y":
        print("Aborting installation. No changes were made.")
        sys.exit(0)

    print("\n--- Step 1: Updating package lists (apt-get update) ---")
    if run_command("sudo apt-get update") != 0:
        print("\n[-] Error: Failed to update package lists.")
        print("Please check your internet connection and repository sources.")
        sys.exit(1)
    print("\n[+] Package lists updated successfully.")

    print("\n--- Step 2: Installing selected packages ---")
    packages_str = " ".join(PACKAGES_TO_INSTALL)
    install_command = "sudo apt-get install -y " + packages_str

    if run_command(install_command) != 0:
        print("\n[-] Error: Failed to install one or more packages.")
        print("You can try installing them manually.")
        sys.exit(1)

    print("\n==============================================")
    print("*** Installation Complete!      ***")
    print("==============================================")
    print("The selected packages have been installed.")
    print("\nTo configure desktop effects, run 'ccsm' from your terminal.")


if __name__ == "__main__":
    # Ensure the script is not run as root directly
    if os.geteuid() == 0:
        print(
            "[-] Please do not run this script as root. It will use 'sudo' when needed."
        )
        sys.exit(1)
    main()
