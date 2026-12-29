# Systems

Strange attractor systems are defined by their differential equations. *attractors* comes with 20+ pre-defined systems, all of them registered in the `SystemRegistry`.

## Basic usage

```python
from attractors import SolverRegistry, SystemRegistry, integrate_system

system = SystemRegistry.get("lorenz")
solver = SolverRegistry.get("rk4")

trajectory, time = integrate_system(system, solver, steps=10000, dt=0.01)
```

To obtain the 3D coordinates of an attractor, we need to solve 3 non-linear ODEs, one for each dimension. The solution can be derived via approximation using the [Runge-Kutta](https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods) methods. In the above snippet, `trajectory` contains the X, Y and Z coordinates for each step, and `time` contains the corresponding time points.

Numba compiles the system the first time it is used, so there is an initial overhead.

## Parameters and initial coordinates

Each system comes with default parameters and initial coordinates. They can be changed as follows:

```python
import numpy as np

system.set_params(np.array([10.0, 99.96, 8 / 3]))
system.set_init_coord(np.array([10.0, 10.0, 10.0]))
```

The parameters should be in the same order as `system.param_names`.

!!! note

    `SystemRegistry.get` returns the same instance every time, so any changes will persist. To keep the defaults, create a copy instead:

    ```python
    from dataclasses import replace

    system = SystemRegistry.get("rossler")
    custom = replace(system, params=np.array([0.1, 0.1, 14.0]))
    ```

## Available systems

A list of systems can be obtained via `SystemRegistry.list_systems()`.

| System | Default parameters |
| --- | --- |
| `bouali_type_1` | k=0.02, b=0.2, mu=0.4, p=10, q=0.1, s=50 |
| `bouali_type_2` | a=4, b=1, c=1.4, s=2.8, alpha=1, beta=1 |
| `bouali_type_3` | gamma=1, mu=0.001, alpha=3, beta=2.2 |
| `burke_shaw` | s=10, v=4.272 |
| `chen` | a=35, b=3, c=28 |
| `chen_lee` | a=5, b=-10, c=-0.38 |
| `chen_lu` | a=36, b=3, c=17 |
| `dadras` | a=3, b=2.7, c=1.7, d=2, h=9 |
| `dequan_li` | a=40, c=1.833, d=0.16, e=0.65, k=55, f=20 |
| `finance` | a=0, b=0.1, c=1 |
| `hadley` | a=0.2, b=4, f=8, g=1 |
| `halvorsen` | a=1.89 |
| `langford` | alpha=0.95, beta=0.7, lmbda=0.6, omega=3.5, rho=0.25, epsilon=0.1 |
| `lorenz` | sigma=10, rho=28, beta=2.6667 |
| `lotka_volterra` | a=2.9851, b=3, c=2 |
| `moore_spiegel` | t=20, r=100 |
| `newton_leipnik` | alpha=0.4, beta=0.175 |
| `nose_hoover` | a=1 |
| `rabinovich_fabrikant` | alpha=1.1, gamma=0.87 |
| `rikitake` | a=5, mu=2 |
| `rossler` | a=0.2, b=0.2, c=5.7 |
| `rucklidge` | k=2, alpha=6.7 |
| `sakarya` | a=0.4, b=0.3 |
| `shimizu_morioka` | a=0.45, B=0.75 |
| `thomas` | b=0.208 |
| `three_cell_cnn` | p1=1.24, p2=1.1, r=4.4, s=3.21 |
| `wang_sun` | a=0.2, b=-0.01, c=1, d=-0.4, e=-1, f=-1 |
| `yu_wang` | a=10, b=40, c=2, d=2.5 |

## Step size

`dt=0.01` works for all of the above systems with `rk4`. With larger step sizes, some systems can diverge (`dequan_li` and `yu_wang` do at `dt=0.05`).

## Adding a new system

New systems can be added easily with the registry:

```python
from attractors.type_defs import Vector


@SystemRegistry.register(
    name="my_system",
    default_params=np.array([1.0, 1.0, 1.0]),
    param_names=["a", "b", "c"],
    init_coord=np.array([0.1, 0.1, 0.1]),
    reference="Sprott, J. C. (1994), case B",
)
def my_system(state: Vector, params: Vector) -> Vector:
    x, y, z = state
    a, b, c = params
    return np.array([a * y * z, x - b * y, c - x * y], dtype=np.float64)


trajectory, _ = integrate_system(SystemRegistry.get("my_system"), solver, steps=10000, dt=0.01)
```

To add a system to the package itself, check out the [contributing guide](https://github.com/vdesmond/attractors/blob/main/CONTRIBUTING.md#contributing-new-attractors).
