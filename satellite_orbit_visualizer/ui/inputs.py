"""Input widgets and parsing workflow for orbit parameters."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from astropy import units as u
from astropy.time import Time
import streamlit as st

from orbit.propagation import list_available_models
from utils.parser import parse_epoch_input, parse_vector_input


@dataclass
class OrbitInputParams:
    """Container for all UI-derived orbit input parameters."""

    input_type: str
    propagation_time_days: float
    tle_line1: str = ""
    tle_line2: str = ""
    r_input: Optional[u.Quantity] = None
    v_input: Optional[u.Quantity] = None
    epoch_input: Optional[Time] = None
    propagation_model: str = "Vallado"
    orbit_label: str = ""
    can_propagate: bool = False


def _render_tle_inputs() -> tuple[str, str]:
    """Render TLE input fields."""
    st.subheader("Enter TLE Data")
    tle_line1 = st.text_input(
        "TLE Line 1",
        "1 25544U 98067A   23337.51139414  .00002165  00000+0  10375-3 0  9997",
        help="First line of the TLE",
    )
    tle_line2 = st.text_input(
        "TLE Line 2",
        "2 25544  51.6416 247.4627 0005703 203.2209 156.8837 15.49887700405230",
        help="Second line of the TLE",
    )
    return tle_line1, tle_line2


def _render_vector_inputs() -> tuple[Optional[u.Quantity], Optional[u.Quantity], Optional[Time]]:
    """Render and parse position, velocity, and epoch inputs."""
    st.subheader("Enter Position and Velocity Vectors (ECI, km, km/s)")
    st.markdown("**Example for ISS (approximate):**")
    st.markdown("R: [6779.8, 0.0, 0.0] km")
    st.markdown("V: [0.0, 7.66, 0.0] km/s")

    r_text = st.text_input("Position Vector (km, comma-separated)", "6779.8, 0.0, 0.0")
    v_text = st.text_input("Velocity Vector (km/s, comma-separated)", "0.0, 7.66, 0.0")

    r_input: Optional[u.Quantity] = None
    v_input: Optional[u.Quantity] = None
    try:
        r_input = parse_vector_input(r_text, u.km)
        v_input = parse_vector_input(v_text, u.km / u.s)
    except ValueError:
        st.error("Invalid input for position or velocity vectors. Please enter comma-separated numbers.")

    epoch_text = st.text_input("Epoch (YYYY-MM-DD HH:MM:SS)", Time.now().isot.split(".")[0])
    epoch_input: Optional[Time] = None
    try:
        epoch_input = parse_epoch_input(epoch_text)
    except ValueError:
        st.error("Invalid epoch format. Please use YYYY-MM-DD HH:MM:SS.")

    return r_input, v_input, epoch_input


def render_orbit_inputs() -> OrbitInputParams:
    """Render orbit inputs and return parsed parameter object."""
    st.header("Orbit Input")

    input_type = st.radio(
        "Select Input Type:",
        ("Two-Line Elements (TLE)", "Position and Velocity Vectors"),
        key="input_type_selector",
    )

    propagation_time_days = st.slider(
        "Propagation Time (days)",
        min_value=0.1,
        max_value=30.0,
        value=1.0,
        step=0.1,
    )

    params = OrbitInputParams(input_type=input_type, propagation_time_days=propagation_time_days)

    model_options = list_available_models(input_type)
    params.propagation_model = st.selectbox(
        "Propagation Model",
        model_options,
        index=0,
        help="Choose numerical propagation model. SGP4 is available for TLE input only.",
    )
    params.orbit_label = st.text_input(
        "Orbit Label (optional)",
        "",
        help="Used in legend when plotting multiple orbits.",
    )

    if input_type == "Two-Line Elements (TLE)":
        params.tle_line1, params.tle_line2 = _render_tle_inputs()
        params.can_propagate = bool(params.tle_line1 and params.tle_line2)
    else:
        params.r_input, params.v_input, params.epoch_input = _render_vector_inputs()
        params.can_propagate = (
            params.r_input is not None and params.v_input is not None and params.epoch_input is not None
        )

    st.write(f"Selected propagation time: {propagation_time_days} days")
    return params
