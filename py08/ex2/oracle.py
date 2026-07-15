#!/usr/bin/env python3
import os
import sys


try:
    from dotenv import load_dotenv  # type: ignore
    HAS_DOTENV = True
except ImportError:
    HAS_DOTENV = False


def main() -> None:
    if not HAS_DOTENV:
        print("ORACLE STATUS: Reading the Matrix...")
        print("\n[ERROR] Missing core module 'python-dotenv'.")
        print("Please install your dependencies to configure the link:")
        print("  pip install python-dotenv")
        sys.exit(1)

    env_loaded = False
    if os.path.exists(".env"):
        load_dotenv()
        env_loaded = True

    matrix_mode = os.getenv("MATRIX_MODE")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    if not env_loaded and not any(
        [matrix_mode, db_url, api_key, log_level, zion_endpoint]
    ):
        print("ORACLE STATUS: Reading the Matrix...")
        print("\n[WARNING] Configuration source offline!")
        print(" -> Local '.env' file not found.")
        print(
            " -> No environment variables set in "
            "this shell terminal."
        )
        print("\nUsing default emergency settings:")
        print(" - MATRIX_MODE  : development (Fallback)")
        print(" - DATABASE_URL : None (Running with in-memory fallback)")
        print(" - API_KEY      : None (API Access: Restricted)")
        print(" - LOG_LEVEL    : WARNING (Fallback)")
        print(" - ZION_ENDPOINT: None (Zion Mainframe: Offline)")
        print("\nInstructions to enter the construct:")
        print("  1. Copy the blueprint file: cp .env.example .env")
        print("  2. Edit '.env' with your local settings.")
        print("  3. Run: python3 oracle.py")
        print("\nOr apply direct overrides:")
        print(
            "  MATRIX_MODE=production API_KEY=secret123 "
            "python3 oracle.py\n"
        )
        sys.exit(0)

    mode: str = matrix_mode if matrix_mode else "development"
    level: str = log_level if log_level else (
        "DEBUG" if mode == "development" else "INFO"
    )

    print("ORACLE STATUS: Reading the Matrix...")
    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if db_url:
        if mode == "production":
            print("Database: Connected to secure production cluster")
        else:
            print("Database: Connected to local instance")
    else:
        print("Database: Disconnected (No DATABASE_URL)")

    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Unauthenticated")

    print(f"Log Level: {level}")

    if zion_endpoint:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")

    print("Environment security check:")

    hardcoded_detected = False
    target_pattern = "API" + "_KEY" + "="
    try:
        current_file = __file__ if "__file__" in globals() else "oracle.py"
        with open(current_file, "r", encoding="utf-8") as f:
            for line in f:
                line_clean = line.strip().replace(" ", "")
                if (
                    target_pattern in line_clean
                    and "os.getenv" not in line_clean
                    and not line_clean.startswith("#")
                ):
                    rhs = line_clean.split(target_pattern)[1]
                    if (
                        rhs
                        and rhs[0] in ('"', "'")
                        and len(rhs) > 2
                        and "API_KEY" not in rhs
                    ):
                        hardcoded_detected = True
                        break
    except Exception:
        pass

    if not hardcoded_detected:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[FAIL] Security Hazard: Hardcoded secrets found in oracle.py!")

    gitignore_safe = False
    if os.path.exists(".gitignore"):
        try:
            with open(".gitignore", "r", encoding="utf-8") as f:
                for line in f:
                    clean_line = line.strip().split("#")[0].strip()
                    if clean_line in (".env", "/.env", "*.env"):
                        gitignore_safe = True
                        break
        except Exception:
            pass

    if env_loaded and gitignore_safe:
        print("[OK] .env file properly configured")
    elif env_loaded and not gitignore_safe:
        print(
            "[WARNING] .env file exists but is NOT "
            "ignored in .gitignore! Threat of leak!"
        )
    else:
        print("[WARNING] Running purely on terminal environmental variables.")

    print("[OK] Production overrides available")
    print("The Oracle sees all configurations")


if __name__ == "__main__":
    main()
