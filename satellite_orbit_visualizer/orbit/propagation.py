"""Orbit propagation functions with selectable propagators."""

from __future__ import annotations

from typing import Callable, List, Literal

import numpy as np
from astropy import units as u
from astropy.time import Time
import poliastro.twobody.propagation as propagation
from sgp4.api import Satrec

from .orbit_utils import build_propagation_epochs, create_orbit_from_tle, create_orbit_from_vectors

PropagationModel = Literal["Vallado", "Cowell", "Farnocchia", "SGP4 (TLE only)"]


def list_available_models(input_type: str) -> list[str]:
    """
    Return available propagation models for a given input type.

    Args:
        input_type: Either TLE or position/velocity vector mode label from UI.
    """
    base_models = ["Vallado", "Cowell", "Farnocchia"]
    if input_type == "Two-Line Elements (TLE)":
        return [*base_models, "SGP4 (TLE only)"]
    return base_models


def _resolve_poliastro_propagator(model: str) -> Callable:
    """Resolve a human-readable model name to a poliastro propagator function."""
    normalized = model.strip().lower()
    mapping = {
        "vallado": "vallado",
        "cowell": "cowell",
        "farnocchia": "farnocchia",
    }
    attr_name = mapping.get(normalized)
    if not attr_name:
        raise ValueError(f"Unsupported propagation model: {model}")

    propagator = getattr(propagation, attr_name, None)
    if propagator is None:
        raise ValueError(f"Propagation model '{model}' is not available in this poliastro version.")
    return propagator


def _propagate_positions(
    orbit,
    propagation_time_days: float = 1.0,
    samples: int = 100,
    propagation_model: str = "Vallado",
) -> np.ndarray:
    """Propagate orbit through sampled epochs and return ECI positions in km."""
    propagator = _resolve_poliastro_propagator(propagation_model)
    epochs = build_propagation_epochs(orbit.epoch, propagation_time_days, samples)
    r_points: List[np.ndarray] = []
    for epoch in epochs:
        r_prop = orbit.propagate(epoch, propagator=propagator).r.to(u.km).value
        r_points.append(r_prop)
    return np.array(r_points)


def _propagate_tle_with_sgp4(
    tle_line1: str,
    tle_line2: str,
    propagation_time_days: float = 1.0,
    samples: int = 100,
) -> np.ndarray:
    """Propagate from TLE using direct SGP4 evaluation over sampled epochs."""
    orbit = create_orbit_from_tle(tle_line1, tle_line2)
    satellite = Satrec.twoline2rv(tle_line1, tle_line2)
    epochs = build_propagation_epochs(orbit.epoch, propagation_time_days, samples)
    r_points: List[np.ndarray] = []

    for epoch in epochs:
        error_code, position_km, _ = satellite.sgp4(epoch.jd1, epoch.jd2)
        if error_code != 0:
            raise RuntimeError(f"SGP4 propagation failed with error code {error_code}.")
        r_points.append(np.array(position_km))

    return np.array(r_points)


def propagate_from_tle(
    tle_line1: str,
    tle_line2: str,
    propagation_time_days: float = 1.0,
    samples: int = 100,
    propagation_model: PropagationModel = "Vallado",
) -> np.ndarray:
    """Propagate an orbit initialized from TLE lines."""
    if propagation_model == "SGP4 (TLE only)":
        return _propagate_tle_with_sgp4(
            tle_line1,
            tle_line2,
            propagation_time_days=propagation_time_days,
            samples=samples,
        )

    orbit = create_orbit_from_tle(tle_line1, tle_line2)
    return _propagate_positions(
        orbit,
        propagation_time_days=propagation_time_days,
        samples=samples,
        propagation_model=propagation_model,
    )


def propagate_from_rv(
    r: u.Quantity,
    v: u.Quantity,
    epoch: Time,
    propagation_time_days: float = 1.0,
    samples: int = 100,
    propagation_model: PropagationModel = "Vallado",
) -> np.ndarray:
    """Propagate an orbit initialized from position/velocity vectors."""
    if propagation_model == "SGP4 (TLE only)":
        raise ValueError("SGP4 model is only supported for TLE input.")

    orbit = create_orbit_from_vectors(r, v, epoch)
    return _propagate_positions(
        orbit,
        propagation_time_days=propagation_time_days,
        samples=samples,
        propagation_model=propagation_model,
    )
