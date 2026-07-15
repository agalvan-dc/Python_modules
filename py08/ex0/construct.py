#!/usr/bin/python3

import sys
import os
import site


def is_in_virtualenv() -> bool:
    if hasattr(sys, 'real_prefix'):
        return True
    if hasattr(sys, 'base_prefix'):
        return sys.prefix != sys.base_prefix
    return False


def main() -> None:
    if not is_in_virtualenv():
        print("MATRIX STATUS: You're still plugged in")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print(r"matrix_env\Scripts\activate # On Windows")
        print("Then run this program again.")
    else:
        venv_path = sys.prefix
        venv_name = os.path.basename(venv_path)

        paths = site.getsitepackages()
        pkg_path = next((p for p in paths if 'site-packages' in p), paths[0])

        print("MATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {venv_name}")
        print(f"Environment Path: {venv_path}")
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print("Package installation path:")
        print(f"{pkg_path}")


if __name__ == "__main__":
    main()
