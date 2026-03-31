# Complex Cube Rotation Visualization

This project is a **3D cube visualization** implemented in Python using **Pygame**, designed as an exercise in **geometry, computer graphics, and visualization**. The program demonstrates a cube rotating smoothly around multiple axes (X and Z), allowing users to observe the effects of 3D rotation and perspective projection in real-time.  

## Features

- **3D cube representation**: The cube is defined by vertices and edges in 3D space.  
- **Rotation around multiple axes**: The cube rotates around both the X and Z axes simultaneously, providing a more dynamic and realistic 3D effect.  
- **Perspective projection**: 3D points are projected onto a 2D screen using a simple perspective transformation, making the cube appear three-dimensional.  
- **Interactive visualization**: Uses Pygame to render the cube in real-time, with smooth animation at a fixed frame rate.  

## Learning Objectives

- Understand how to represent 3D objects using **vertices and edges**.  
- Implement **rotation matrices** for multiple axes.  
- Apply **perspective projection** to convert 3D coordinates to 2D screen coordinates.  
- Practice using **Pygame** for graphics and animation.  

## Usage

1. Make sure you have Python and Pygame installed:

   ```bash
   pip install pygame

2. Run the visualization:
    ```bash
   python spinning_cube.py

3. A window will open showing a cube rotating around the X and Z axes. Close the window to exit.

## Possible improvements

- Fixing the visual bug with stretching cubes edges
- Add different disply modes or cube configurations