# Satellite Orbit Visualizer

A modular Streamlit app to propagate and visualize satellite orbits from:
- TLE (Two-Line Elements)
- Position/Velocity vectors

It supports multiple propagation models and can plot multiple orbits in one 3D scene.

## 1. Prerequisites

1. Install Python `3.10+` (recommended).
2. Open a terminal in the project folder:
   - `d:\Rahul\Other\Gitlab\Orbit Visualization\satellite_orbit_visualizer`
3. (Recommended) Create a virtual environment.

## 2. Setup

1. Create virtual environment:
   - Windows PowerShell:
   ```powershell
   python -m venv .venv
   ```
2. Activate virtual environment:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## 3. Run the App

1. Start Streamlit:
   ```powershell
   streamlit run app.py
   ```
2. Browser should open automatically. If not, open the URL shown in terminal (usually `http://localhost:8501`).

## 4. How to Use (Step by Step)

1. Choose input type:
   - `Two-Line Elements (TLE)`
   - `Position and Velocity Vectors`
2. Select `Propagation Time (days)`.
3. Select `Propagation Model`:
   - `Vallado` (default)
   - `Cowell`
   - `Farnocchia`
   - `SGP4 (TLE only)` (only in TLE mode)
4. Optional: set `Orbit Label`.
5. Enter orbit data:
   - TLE: both TLE lines
   - Vector mode: position vector, velocity vector, epoch
6. Click one action:
   - `Propagate Orbit`: replace existing plotted orbits with the new one
   - `Add Orbit`: keep existing plots and append a new orbit
   - `Clear Orbits`: remove all plotted orbits
7. View the 3D orbit plot in the right panel.

## 5. Input Formats

### TLE Mode
- `TLE Line 1`: full first line
- `TLE Line 2`: full second line

### Vector Mode
- Position: comma-separated 3 values in km  
  Example: `6779.8, 0.0, 0.0`
- Velocity: comma-separated 3 values in km/s  
  Example: `0.0, 7.66, 0.0`
- Epoch format: `YYYY-MM-DD HH:MM:SS`  
  Example: `2026-03-09 12:00:00`

## 6. Troubleshooting

1. `ModuleNotFoundError`:
   - Ensure venv is active
   - Re-run `pip install -r requirements.txt`
2. Invalid vector error:
   - Must be numeric and exactly 3 values
3. Invalid epoch format:
   - Use `YYYY-MM-DD HH:MM:SS`
4. SGP4 error in TLE mode:
   - Check TLE validity and date freshness
5. Port issue:
   - Run with custom port:
   ```powershell
   streamlit run app.py --server.port 8502
   ```

## 7. Project Structure

```text
satellite_orbit_visualizer/
├── app.py
├── requirements.txt
├── orbit/
│   ├── __init__.py
│   ├── orbit_utils.py
│   └── propagation.py
├── ui/
│   ├── __init__.py
│   ├── inputs.py
│   └── layout.py
├── utils/
│   ├── __init__.py
│   └── parser.py
└── visualization/
    ├── __init__.py
    └── plotter.py
```

## 8. Optional Dev Check

Run a syntax compile check:
```powershell
python -m compileall .
```
