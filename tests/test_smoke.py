"""Smoke test: confirms the package is installed and importable."""

from importlib.metadata import version

import app


def test_package_imports() -> None:
    assert app.__version__ == version("evalforge")