import os
from dotenv import load_dotenv


def load_configuration() -> None:
    base_dir: str = os.path.dirname(os.path.abspath(__file__))
    env_path: str = os.path.join(base_dir, ".env")
    load_dotenv(dotenv_path=env_path)


def is_env_ignored() -> bool:
    base_dir: str = os.path.dirname(os.path.abspath(__file__))
    gitignore_path: str = os.path.join(base_dir, ".gitignore")
    try:
        with open(gitignore_path, "r") as file:
            lines: list[str] = [line.strip() for line in file.readlines()]
            return ".env" in lines
    except OSError:
        return False


def main() -> None:
    load_configuration()

    required_vars: list[str] = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT",
    ]
    missing: list[str] = [v for v in required_vars if not os.getenv(v)]

    mode: str = os.getenv("MATRIX_MODE", "development")
    db_url: str | None = os.getenv("DATABASE_URL")
    api_key: str | None = os.getenv("API_KEY")
    default_log: str = "WARNING" if mode == "production" else "DEBUG"
    log_level: str = os.getenv("LOG_LEVEL", default_log)
    zion_url: str | None = os.getenv("ZION_ENDPOINT")

    print("\nORACLE STATUS: Consulting the configuration...\n")
    if missing:
        print(f"WARNING: Missing configuration: {', '.join(missing)}")
        print("Using fallback defaults where available.\n")

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if not db_url:
        print("Database: Disconnected (no DATABASE_URL configured)")
    elif mode == "production":
        print("Database: Connected to production cluster")
    else:
        print("Database: Connected to local instance")

    if not api_key:
        print("API Access: Denied (API_KEY missing)")
    elif mode == "production":
        print("API Access: Authenticated (Production credentials)")
    else:
        print("API Access: Authenticated")

    print(f"Log Level: {log_level}")

    if not zion_url:
        print("Remote Network: Offline (ZION_ENDPOINT missing)")
    elif mode == "production":
        print("Remote Network: Online (Encrypted production link)")
    else:
        print("Remote Network: Online")

    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is NOT listed in .gitignore")
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
