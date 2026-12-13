"""Loads either your exercise module or the reference solution.

Set the environment variable PYKATA_SOLUTIONS=1 to run the tests against
the reference solutions in ../solutions instead of your code.
"""

import importlib
import os
from types import ModuleType


def load_exercise(name: str) -> ModuleType:
    package = "solutions" if os.environ.get("PYKATA_SOLUTIONS") == "1" else "pykata"
    return importlib.import_module(f"{package}.{name}")
