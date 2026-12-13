"""Open the bookstore on Windows without a console window."""

import os
import subprocess
import sys
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent


def launch():
    os.chdir(APP_DIR)
    venv = APP_DIR / ".venv"
    pythonw = venv / "Scripts" / "pythonw.exe"
    if pythonw.is_file() and Path(sys.prefix).resolve() != venv.resolve():
        subprocess.Popen([str(pythonw), str(Path(__file__).resolve())], cwd=APP_DIR)
        return

    bundled_packages = APP_DIR / "runtime" / "python"
    if sys.prefix == sys.base_prefix and bundled_packages.is_dir():
        sys.path.insert(0, str(bundled_packages))

    from main import main

    main()


if __name__ == "__main__":
    try:
        launch()
    except Exception as error:
        from ctypes import windll

        windll.user32.MessageBoxW(
            None, f"{error}\n\nSee CHANGES.md for setup.", "Bookstore could not start", 0x10
        )
        raise SystemExit(1)
