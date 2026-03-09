# Task Documentation: Satellite Orbit Visualizer

This document explains all code files, responsibilities, data flow, and runtime behavior.

## 1. High-Level Architecture

The app follows a modular architecture:
- `ui/` handles Streamlit input and layout
- `orbit/` handles orbit creation and propagation
- `visualization/` handles Plotly chart generation
- `utils/` handles parsing and input validation
- `app.py` orchestrates end-to-end flow

Runtime flow:
1. UI collects and parses user inputs.
2. `app.py` selects propagation pathway.
3. Orbit module computes sampled orbit positions.
4. Results are saved in `st.session_state`.
5. Visualization module renders one or many orbits.

## 2. File-by-File Documentation

## `app.py`

Purpose:
- Main Streamlit entry point and orchestration layer.

Key responsibilities:
- Initializes session keys:
  - `orbit_results`: list of orbit traces
  - `propagated_data`: latest orbit (backward compatibility)
- Handles three actions:
  - `Propagate Orbit` (replace current list)
  - `Add Orbit` (append new trace)
  - `Clear Orbits` (reset all traces)
- Calls propagation functions based on input mode.
- Displays either:
  - multi-orbit plot (`plot_orbits`)
  - single-orbit fallback (`plot_orbit`)

Important functions:
- `_initialize_state()`
- `_build_orbit_label(params)`
- `_handle_propagation(params, append=False)`
- `_render_visualization()`
- `main()`

## `requirements.txt`

Dependencies:
- `numpy`: numerical arrays and sampling
- `astropy`: units and epoch/time handling
- `poliastro`: orbital mechanics and propagators
- `sgp4`: SGP4 model for TLE-based propagation
- `plotly`: 3D plotting engine
- `streamlit`: web UI framework

## `orbit/__init__.py`

Purpose:
- Exposes orbit API at package level.

Exports:
- `propagate_from_tle`
- `propagate_from_rv`
- `list_available_models`

## `orbit/orbit_utils.py`

Purpose:
- Orbit helper utilities and common setup logic.

Functions:
- `create_orbit_from_tle(tle_line1, tle_line2)`
  - builds `Orbit` from Earth + TLE
- `create_orbit_from_vectors(r, v, epoch)`
  - builds `Orbit` from ECI state vectors
- `build_propagation_epochs(epoch, propagation_time_days, samples=100)`
  - creates sampled absolute epochs over the propagation interval

Notes:
- Centralizes orbit construction and epoch sampling to avoid duplicated code.

## `orbit/propagation.py`

Purpose:
- Core propagation logic and model routing.

Main features:
- Supports models:
  - `Vallado`
  - `Cowell`
  - `Farnocchia`
  - `SGP4 (TLE only)`
- Uses poliastro propagators for non-SGP4 paths.
- Uses direct `sgp4.api.Satrec` in SGP4 path.

Functions:
- `list_available_models(input_type)`
  - returns model options depending on input mode
- `_resolve_poliastro_propagator(model)`
  - converts model name to callable propagator
- `_propagate_positions(orbit, propagation_time_days, samples, propagation_model)`
  - propagates over sampled epochs and returns `N x 3` km positions
- `_propagate_tle_with_sgp4(...)`
  - direct SGP4-based propagation for TLE
- `propagate_from_tle(...)`
  - route: SGP4 or poliastro model
- `propagate_from_rv(...)`
  - vector propagation (rejects SGP4)

Error handling:
- Unsupported model name
- Model unavailable in installed poliastro version
- SGP4 non-zero error code
- Invalid use of SGP4 in vector mode

## `ui/__init__.py`

Purpose:
- Re-export UI entry functions.

Exports:
- `configure_page`
- `create_layout_columns`
- `render_orbit_inputs`

## `ui/layout.py`

Purpose:
- Page-level Streamlit layout helpers.

Functions:
- `configure_page()`
  - sets page title, sidebar mode, wide layout, app title
- `create_layout_columns()`
  - returns two columns for input and display

## `ui/inputs.py`

Purpose:
- Render and parse all input widgets.

Data model:
- `OrbitInputParams` dataclass:
  - `input_type`
  - `propagation_time_days`
  - `tle_line1`, `tle_line2`
  - `r_input`, `v_input`, `epoch_input`
  - `propagation_model`
  - `orbit_label`
  - `can_propagate`

Functions:
- `_render_tle_inputs()`
- `_render_vector_inputs()`
  - parses vectors and epoch with error messaging
- `render_orbit_inputs()`
  - full input panel, returns `OrbitInputParams`

Behavior:
- Model dropdown adapts to input mode (`SGP4` only shown for TLE mode).
- Provides optional orbit label for multi-orbit legends.

## `utils/__init__.py`

Purpose:
- Marks `utils` as a package.

## `utils/parser.py`

Purpose:
- Parsing and validation helpers for user-entered text.

Functions:
- `parse_vector_input(text, unit)`
  - parses comma-separated numeric vectors and enforces 3 components
- `parse_epoch_input(text)`
  - parses epoch in ISO UTC format
- `validate_tle_lines(tle_line1, tle_line2)`
  - verifies TLE lines are present

## `visualization/__init__.py`

Purpose:
- Re-export visualization API.

Exports:
- `OrbitTrace`
- `plot_orbit`
- `plot_orbits`

## `visualization/plotter.py`

Purpose:
- Build Plotly 3D visualizations for Earth + orbit trajectories.

Data model:
- `OrbitTrace` dataclass:
  - `label`: legend label
  - `r_points`: `N x 3` km coordinates

Functions:
- `_build_earth_surface()`
  - creates Earth sphere mesh trace
- `plot_orbits(orbits)`
  - renders multiple traces with rotating color palette
- `plot_orbit(r_points)`
  - backward-compatible single-orbit wrapper

Plot conventions:
- ECI coordinates
- axis units in km
- aspect ratio fixed to data

## 3. Session State Design

State keys:
- `orbit_results`: list of dictionaries with:
  - `label`
  - `r_points`
- `propagated_data`: latest propagated orbit points

Why both:
- `orbit_results` powers multi-orbit rendering.
- `propagated_data` preserves compatibility with single-orbit logic.

## 4. Error Handling Strategy

Handled at UI/logic boundaries:
- Invalid numeric vectors
- Invalid epoch text format
- Missing TLE lines
- Unsupported propagator selection
- TLE SGP4 propagation failures

Errors are surfaced using Streamlit status messages, not uncaught exceptions.

## 5. Extensibility Notes

Future additions can be implemented with low coupling:
- New propagators: add mapping in `orbit/propagation.py`
- New input formats: extend `ui/inputs.py` + `utils/parser.py`
- New visual layers: add traces in `visualization/plotter.py`
- Export functionality: add separate service module (CSV/JSON download)
