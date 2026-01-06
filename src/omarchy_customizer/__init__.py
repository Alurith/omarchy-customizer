from pathlib import Path
import importlib.util

BASE_DIR = Path(__file__).resolve().parent


def main() -> None:
    for file in BASE_DIR.glob("install_*.py"):
        print(f"Loaded: {file.name}")
        spec = importlib.util.spec_from_file_location(file.stem, file)
        if not spec or not spec.loader:
            continue
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        if hasattr(module, "main") and callable(module.main):
            module.main()


if __name__ == "__main__":
    main()
