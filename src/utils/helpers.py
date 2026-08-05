"""
General helper utilities for LoanLens AI.

Provides small, reusable functions that keep the rest of the
codebase clean and consistent.
"""

import os


def ensure_directory(path):
    """
    Create a directory if it does not already exist.

    Parameters
    ----------
    path : str
        Directory path to ensure exists.

    Returns
    -------
    str
        The path that was ensured.
    """
    os.makedirs(path, exist_ok=True)
    return path


def format_number(value):
    """
    Format a numeric value with thousands separators.

    Parameters
    ----------
    value : int or float
        Value to format.

    Returns
    -------
    str
        Formatted number string.
    """
    try:
        return f"{value:,.0f}"
    except (TypeError, ValueError):
        return str(value)


def format_percentage(value, decimals=2):
    """
    Format a float as a percentage string.

    Parameters
    ----------
    value : float
        Fractional value (e.g. 0.856 for 85.6%).
    decimals : int
        Number of decimal places.

    Returns
    -------
    str
        Formatted percentage string.
    """
    try:
        return f"{value * 100:.{decimals}f}%"
    except (TypeError, ValueError):
        return str(value)
