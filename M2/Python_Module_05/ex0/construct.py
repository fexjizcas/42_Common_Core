import os
import site
import sys


def is_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def get_site_packages() -> str:
    packages: list[str] = site.getsitepackages()
    if packages:
        return packages[-1]
    return ""


def main() -> None:
    if not is_virtual_env():
        print("LABORATORY STATUS: You are working in the open \n")

        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected \n")

        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system. \n")

        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows \n")

        print("Then run this program again.")
    else:
        env_name: str = os.path.basename(sys.prefix)
        print("LABORATORY STATUS: The laboratory is sealed \n")

        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix} \n")

        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system. \n")

        print("Reagent installation path:")
        print(get_site_packages())


if __name__ == "__main__":
    main()
