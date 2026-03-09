# Content Pack

## 1) LinkedIn Post (about 1000 characters)

After work, I have been building a modular Satellite Orbit Visualizer in Python to strengthen my engineering workflow while solving a practical aerospace problem.

The project uses Streamlit, Poliastro, Astropy, Plotly, and now supports:
- Orbit propagation from TLE and position/velocity vectors
- Selectable models: Vallado, Cowell, Farnocchia, and SGP4 (TLE mode)
- Multi-orbit visualization in one interactive 3D Earth scene
- A clean architecture split into ui, orbit, visualization, and utils modules
- Better parsing and validation for vectors, epochs, and user input errors

Main lesson: architecture is a force multiplier. Once I separated UI, parsing, propagation, and plotting, adding features became faster and safer with less debugging friction. Clear boundaries also reduced regression risk and made testing and onboarding easier.

I am documenting the full structure so others can learn from it and extend it for maneuvers, ground tracks, pass prediction, and mission planning experiments.

## 2) 1-Minute Script (Series: 90 Minutes After Work)

Hi everyone, welcome back to my 90 Minutes After Work series.
Today I am sharing a Python project: a Satellite Orbit Visualizer.
I began with one script and refactored it into a modular structure so it is easier to maintain and extend.

The app now has four clear layers: UI, orbit propagation, visualization, and utilities.
You can input either TLE data or position and velocity vectors, set propagation time, and choose models like Vallado, Cowell, Farnocchia, or SGP4 for TLE mode.

I also added multi-orbit plotting, so multiple trajectories can be compared in one 3D Earth view with labels and legends.
The biggest takeaway is simple: architecture is a feature.
Better structure made feature work faster, safer, and easier to debug.

If you want, I will share a deeper breakdown of the module design in the next episode.

## 3) Instagram Caption (80-90 words)

Built this after work: a modular Satellite Orbit Visualizer in Python. It now supports TLE plus position/velocity inputs, multiple propagation models (Vallado, Cowell, Farnocchia, SGP4), and multi-orbit 3D comparison in one interactive view. Refactoring from one script into clean modules made the project much easier to maintain and extend. Big reminder for builders: architecture is not overengineering, it is long-term speed. Part of my 90 Minutes After Work series. More technical breakdowns, demos, and lessons learned soon. #Python #SpaceTech #Streamlit #DataViz
