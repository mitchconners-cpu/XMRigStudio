"""
core/resources.py

Production resource loader for XMRigStudio.

Handles:
- Development environment
- PyInstaller bundles
- macOS .app
- Windows .exe
- Linux builds
"""

from __future__ import annotations


import sys
from pathlib import Path



def get_base_path() -> Path:
    """
    Returns the correct application base directory.
    """

    # PyInstaller bundle

    if getattr(
        sys,
        "frozen",
        False
    ):

        return Path(
            sys._MEIPASS
        )


    # Normal development

    return Path(
        __file__
    ).resolve().parent.parent



def resource_path(
    relative_path: str
) -> Path:
    """
    Return absolute path to bundled resources.

    Example:

        resource_path(
            "assets/logo.png"
        )

    """

    return (
        get_base_path()
        /
        relative_path
    )



def asset_path(
    filename: str
) -> Path:
    """
    Shortcut for assets.

    Example:

        asset_path(
            "logo.png"
        )

    """

    return resource_path(
        f"assets/{filename}"
    )



def config_path(
    filename: str
) -> Path:
    """
    Shortcut for config files.

    Example:

        config_path(
            "settings.json"
        )

    """

    return resource_path(
        f"config/{filename}"
    )



def resource_exists(
    relative_path: str
) -> bool:
    """
    Check whether a bundled resource exists.
    """

    return resource_path(
        relative_path
    ).exists()
