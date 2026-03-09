"""Utility helpers for orbit creation and propagation setup."""

from __future__ import annotations

import numpy as np
from astropy import units as u
from astropy.time import Time
from poliastro.bodies import Earth
from poliastro.twobody import Orbit


def create_orbit_from_tle(tle_line1: str, tle_line2: str) -> Orbit:
    """Create an Orbit object from TLE lines."""
    return Orbit.from_tle(Earth, tle_line1, tle_line2)


def create_orbit_from_vectors(
    r: u.Quantity,
    v: u.Quantity,
    epoch: Time,
) -> Orbit:
    """Create an Orbit object from position/velocity vectors and epoch."""
    return Orbit.from_vectors(Earth, r, v, epoch=epoch)


def build_propagation_epochs(epoch: Time, propagation_time_days: float, samples: int = 100) -> Time:
    """Build a list of absolute epochs used for plotting propagated points."""
    tof = propagation_time_days * u.day
    return epoch + np.linspace(0, tof.to(u.s).value, samples) * u.s
