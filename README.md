# Beam Deflection Calculator (Macaulay Method)

A Python library for calculating support reactions and generating deflection plots for beams using Macaulay’s Method and the Principle of Superposition.

## Features
- Calculation of statically determinate (**Simply Supported**) and indeterminate (**Fixed-Fixed**, **Cantilever**) systems.
- Support for multiple concentrated loads (**PointLoad**) via the principle of superposition.
- Automated generation of deflection profiles in mm.

## Technologies
- **Python 3.x**
- **NumPy** (mathematical computations and Macaulay functions)
- **Matplotlib** (visualization)

## Installation & Setup

1. Clone the repository:
    git clone [https://github.com/bergruter/beam-deflection-cacl.git](https://github.com/bergruter/beam-deflection-cacl.git) 

2. Install dependencies:
    pip install -r requirements.txt

3. Run the example:
    python main.py

The program generates a deflection plot after execution:

![Plot](assets/deflection.png)

## Mathematical Model

The project is based on the classical Euler-Bernoulli beam theory. An analytical approach is used for calculations, ensuring high precision without the need for complex finite element meshes.

### 1. The Bending Equation
The foundation of the calculations is the differential equation of the beam's elastic curve:

$$EI \frac{d^2y}{dx^2} = M(x)$$

Where:
* $E$ — Modulus of elasticity (Pa);
* $I$ — Area moment of inertia ($m^4$);
* $M(x)$ — Bending moment at point $x$ ($N \cdot m$).

### 2. Macaulay's Method
To describe discontinuous changes in the moment (at points of force application), Macaulay functions (angle brackets) are used. This allows writing a single deflection equation for the entire beam without dividing it into segments:

$$\langle x - a \rangle^n = \begin{cases} 0, & x < a \\ (x - a)^n, & x \ge a \end{cases}$$

By integrating the moment equation twice, we obtain the formula for deflection $y(x)$:

$$EI \cdot y(x) = \iint M(x) \,dx + C_1x + C_2$$

Integration constants $C_1$ and $C_2$ are automatically calculated by the program based on the boundary conditions (beam support types).

### 3. Principle of Superposition
For systems with multiple loads, a linear principle of superposition is applied. The total deflection at any point $x$ is the sum of deflections from each individual force:

$$y_{total}(x) = \sum_{i=1}^{n} y_i(x)$$

## Future Improvements
- Addition of Uniformly Distributed Loads (UDL)
- Data export to Excel or JSON
- Support for variable cross-section beams
- Unit tests
