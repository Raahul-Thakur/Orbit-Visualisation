"""Parsing and validation helpers for user inputs."""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from astropy import units as u
from astropy.time import Time


def parse_vector_input(text: str, unit: u.Quantity) -> np.ndarray:
    """
    Parse a comma-separated 3D vector text into an astropy Quantity vector.

    Raises:
        ValueError: If parsing fails or vector length is not 3.
    """
    values = [float(x.strip()) for x in text.split(",")]
    if len(values) != 3:
        raise ValueError("Vector must have exactly 3 components.")
    return np.array(values) * unit


def parse_epoch_input(text: str) -> Time:
    """
    Parse an ISO-like epoch string in UTC.

    Raises:
        ValueError: If epoch format is invalid.
    """
    return Time(text, format="iso", scale="utc")


def validate_tle_lines(tle_line1: str, tle_line2: str) -> Tuple[bool, Optional[str]]:
    """Validate TLE inputs are present."""
    if not tle_line1.strip() or not tle_line2.strip():
        return False, "Please enter both TLE lines."
    return True, None
