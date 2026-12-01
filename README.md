# 2D Vectors & Trigonometry for Game and AR Movement

A Python utility module demonstrating how **2D vectors** and **right-triangle trigonometry** solve real-world movement, rotation, and speed-normalization problems in video games and Augmented Reality (AR) applications.

Created as a companion program for **MAT 154-01: College Algebra and Trigonometry** (SUNY Schenectady County Community College, Fall 2026) by **Sheikh Ghayas Saleem**.

## Math Concepts Implemented

* **Component Form ($\vec{v} = \langle x, y \rangle$):** Represents horizontal ($x$) and vertical ($y$) change or velocity.
* **Magnitude ($\|\vec{v}\| = \sqrt{x^2 + y^2}$):** Computes vector length or overall movement speed using `math.hypot(x, y)`.
* **Direction Angle ($\theta$):** Uses `math.atan2(y, x)` to find the standard-position angle in $[0^\circ, 360^\circ)$ (and radians) across all four quadrants without sign errors.
* **Vector Normalization ($\hat{v} = \frac{\vec{v}}{\|\vec{v}\|}$):** Prevents the diagonal movement speed bug (where moving $\langle 1, 1 \rangle$ gives a speed of $\sqrt{2} \approx 1.414\times$) and scales movement cleanly to a target speed.
* **Polar-to-Component Conversion:** Reconstructs $\langle x, y \rangle$ from speed and angle using $x = \|\vec{v}\|\cos\theta$ and $y = \|\vec{v}\|\sin\theta$.

## How to Run

No third-party packages are required (uses Python's built-in `math` and `dataclasses` modules):

```bash
python vector_trig_demo.py
