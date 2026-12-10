import importlib


REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def check_reagent(name: str) -> tuple[bool, str]:
    try:
        module = importlib.import_module(name)
        version: str = str(getattr(module, "__version__", "unknown"))
        return (True, version)
    except ImportError:
        return (False, "")


def main() -> None:
    print("REAGENT STATUS: Loading reagents... \n")
    print("Checking dependencies:")

    all_present: bool = True
    for name, description in REAGENTS.items():
        installed, version = check_reagent(name)
        if installed:
            print(f"[OK] {name} ({version}) - {description} ready")
        else:
            print(f"[MISSING] {name} - {description} not available")
            all_present = False

    if not all_present:
        print("\nMissing reagents detected! To install them:")
        print("  With pip:    pip install -r ex0/requirements.txt")
        print("  With Poetry: poetry install")
        return

    print("\npip vs Poetry:")
    print(
        "   requirements.txt declares what to install; "
        "   pip resolves it at install time."
    )
    print(
        "pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved"
    )
    print(" versions in poetry.lock so every install is identical.\n")
    print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
