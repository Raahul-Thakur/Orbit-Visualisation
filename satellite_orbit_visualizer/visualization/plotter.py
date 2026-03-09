"""Plotly orbit visualization helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from astropy import units as u
from poliastro.bodies import Earth
import plotly.graph_objects as go


@dataclass
class OrbitTrace:
    """Single orbit trace data for plotting."""

    label: str
    r_points: np.ndarray


def _build_earth_surface() -> go.Surface:
    """Build the Earth surface object."""
    r_earth = Earth.R.to(u.km).value
    theta = np.linspace(0, 2 * np.pi, 100)
    phi = np.linspace(0, np.pi, 100)
    x_earth = r_earth * np.outer(np.cos(theta), np.sin(phi))
    y_earth = r_earth * np.outer(np.sin(theta), np.sin(phi))
    z_earth = r_earth * np.outer(np.ones(100), np.cos(phi))

    return go.Surface(
        x=x_earth,
        y=y_earth,
        z=z_earth,
        colorscale=[[0, "blue"], [1, "blue"]],
        showscale=False,
        opacity=0.8,
        name="Earth",
        hoverinfo="skip",
    )


def plot_orbits(orbits: Sequence[OrbitTrace]) -> go.Figure:
    """
    Generate a 3D Plotly figure showing Earth and one or more propagated orbits.

    Args:
        orbits: Sequence of orbit trace objects.

    Returns:
        Plotly figure object.
    """
    fig = go.Figure(data=[_build_earth_surface()])

    color_cycle = [
        "#D62728",
        "#1F77B4",
        "#2CA02C",
        "#FF7F0E",
        "#9467BD",
        "#17BECF",
        "#8C564B",
        "#E377C2",
    ]

    for idx, orbit in enumerate(orbits):
        color = color_cycle[idx % len(color_cycle)]
        fig.add_trace(
            go.Scatter3d(
                x=orbit.r_points[:, 0],
                y=orbit.r_points[:, 1],
                z=orbit.r_points[:, 2],
                mode="lines",
                name=orbit.label,
                line={"color": color, "width": 3},
            )
        )

    fig.update_layout(
        title="Satellite Orbit Visualization",
        scene={
            "xaxis_title": "X (km)",
            "yaxis_title": "Y (km)",
            "zaxis_title": "Z (km)",
            "aspectmode": "data",
        },
        height=700,
        width=800,
        margin={"l": 0, "r": 0, "b": 0, "t": 40},
    )
    return fig


def plot_orbit(r_points: np.ndarray) -> go.Figure:
    """
    Backward-compatible wrapper for plotting a single orbit.

    Args:
        r_points: Array of shape (N, 3) with (x, y, z) coordinates in km.
    """
    return plot_orbits([OrbitTrace(label="Satellite Orbit", r_points=r_points)])
