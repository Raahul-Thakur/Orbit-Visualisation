"""Main Streamlit entry point for satellite orbit visualization."""

from __future__ import annotations

import streamlit as st

from orbit.propagation import propagate_from_rv, propagate_from_tle
from ui.inputs import OrbitInputParams, render_orbit_inputs
from ui.layout import configure_page, create_layout_columns
from utils.parser import validate_tle_lines
from visualization.plotter import OrbitTrace, plot_orbit, plot_orbits


def _initialize_state() -> None:
    """Initialize required session state keys."""
    if "orbit_results" not in st.session_state:
        st.session_state["orbit_results"] = []


def _build_orbit_label(params: OrbitInputParams) -> str:
    """Build user-friendly label for each propagated orbit trace."""
    if params.orbit_label.strip():
        return params.orbit_label.strip()

    next_index = len(st.session_state.get("orbit_results", [])) + 1
    model = params.propagation_model
    mode = "TLE" if params.input_type == "Two-Line Elements (TLE)" else "R/V"
    return f"Orbit {next_index} ({mode}, {model})"


def _handle_propagation(params: OrbitInputParams, append: bool = False) -> None:
    """Handle propagation action and write results to session state."""
    try:
        orbit_points = None
        if params.input_type == "Two-Line Elements (TLE)":
            valid, message = validate_tle_lines(params.tle_line1, params.tle_line2)
            if not valid:
                st.error(message or "Invalid TLE inputs.")
                return

            orbit_points = propagate_from_tle(
                params.tle_line1,
                params.tle_line2,
                propagation_time_days=params.propagation_time_days,
                propagation_model=params.propagation_model,
            )
        else:
            if not params.can_propagate:
                st.error("Please correct the input for position, velocity, and epoch.")
                return

            orbit_points = propagate_from_rv(
                params.r_input,
                params.v_input,
                params.epoch_input,
                propagation_time_days=params.propagation_time_days,
                propagation_model=params.propagation_model,
            )

        if orbit_points is None:
            st.error("Propagation did not produce any orbit data.")
            return

        if not append:
            st.session_state["orbit_results"] = []

        orbit_label = _build_orbit_label(params)
        st.session_state["orbit_results"].append({"label": orbit_label, "r_points": orbit_points})

        # Keep backward compatibility with previous single-orbit key.
        st.session_state["propagated_data"] = orbit_points
        st.success("Orbit propagated successfully!")
    except Exception as exc:
        st.error(f"Failed to propagate orbit: {exc}")


def _render_visualization() -> None:
    """Render orbit chart if propagation output exists."""
    st.header("Orbit Visualization")
    orbit_results = st.session_state.get("orbit_results", [])
    propagated_data = st.session_state.get("propagated_data")

    if orbit_results:
        traces = [OrbitTrace(label=item["label"], r_points=item["r_points"]) for item in orbit_results]
        fig = plot_orbits(traces)
        st.plotly_chart(fig, use_container_width=True)
    elif propagated_data is not None:
        # Backward-compatible display path.
        fig = plot_orbit(propagated_data)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Enter orbit details and click 'Propagate Orbit' to see the visualization.")


def main() -> None:
    """Run the Streamlit application."""
    _initialize_state()
    configure_page()
    input_col, display_col = create_layout_columns()

    with input_col:
        params = render_orbit_inputs()
        action_col1, action_col2, action_col3 = st.columns(3)
        with action_col1:
            propagate_clicked = st.button("Propagate Orbit")
        with action_col2:
            add_clicked = st.button("Add Orbit")
        with action_col3:
            clear_clicked = st.button("Clear Orbits")

        if propagate_clicked:
            _handle_propagation(params, append=False)
        if add_clicked:
            _handle_propagation(params, append=True)
        if clear_clicked:
            st.session_state["orbit_results"] = []
            st.session_state["propagated_data"] = None
            st.info("Cleared all orbit traces.")

    with display_col:
        _render_visualization()


if __name__ == "__main__":
    main()
