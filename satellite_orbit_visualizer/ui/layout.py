"""Layout helpers for Streamlit app structure."""

from __future__ import annotations

import streamlit as st


def configure_page() -> None:
    """Set Streamlit page configuration and page title."""
    st.set_page_config(
        page_title="Satellite Orbit Visualizer",
        initial_sidebar_state="expanded",
        layout="wide",
    )
    st.title("Satellite Orbit Visualizer")


def create_layout_columns():
    """Create and return input and display columns."""
    return st.columns([0.4, 0.6])
