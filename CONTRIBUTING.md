# Contributing to Attractors

Thank you for your interest in contributing! This guide covers the project architecture and how to contribute new attractors, solvers, themes, or improvements.

## Table of Contents

- [Getting Started](#getting-started)
- [Architecture Overview](#architecture-overview)
- [Contributing New Attractors](#contributing-new-attractors)
- [Contributing New Solvers](#contributing-new-solvers)
- [Contributing Themes](#contributing-themes)
- [Code Standards](#code-standards)
- [Submitting Changes](#submitting-changes)

## Getting Started

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/attractors.git
   cd attractors
   ```

2. **Install [uv](https://docs.astral.sh/uv/)** (recommended)
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. **Install dependencies**
   ```bash
   uv sync --all-groups
   ```

4. **Run tests to verify setup**
   ```bash
   uv run pytest
   ```

### Development Tools

```bash
uv run ruff format              # Format code
uv run ruff check --fix .       # Lint code
uv run mypy src/                # Type check
uv run pytest                   # Run tests
uv run pytest --cov             # Run tests with coverage
```

## Architecture Overview

The package uses a modular, registry-based architecture:

### 1. **Systems** ([src/attractors/systems/](src/attractors/systems/))

Define differential equations governing chaotic systems:
- **Equations**: Mathematical model (ODEs)
- **Parameters**: System constants (e.g., σ, ρ, β for Lorenz)
- **Metadata**: Name, reference, initial coordinates, plot limits

All systems register with `SystemRegistry`. This is the most active area for contributions—use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md) for new attractors!

### 2. **Solvers** ([src/attractors/solvers/](src/attractors/solvers/))

Numba-accelerated numerical integration methods (Euler, RK2, RK3, RK4, RK5). Registered in `SolverRegistry`.

### 3. **Themes** ([src/attractors/themes/](src/attractors/themes/))

Visual styling for plots.

### 4. **Visualizers** ([src/attractors/visualizers/](src/attractors/visualizers/))

Rendering engines for static and animated plots.

### Data Flow

```
System → Solver → Trajectory → Visualizer → Plot
   ↓        ↓                      ↓
Registry Registry              ThemeManager
```

## Contributing New Attractors

### Step-by-Step Guide

#### 1. Choose a System

Select a chaotic attractor that:
- Exhibits chaotic behavior
- Has known stable parameters
- Is visually interesting

#### 2. Create System File

Create a new file in `src/attractors/systems/` named `<attractor_name>.py`:

```python
from __future__ import annotations

import numpy as np

from attractors.systems.registry import SystemRegistry
from attractors.type_defs import Vector


@SystemRegistry.register(
    name="sprott_b",
    default_params=np.array([1.0, 1.0, 1.0]),
    param_names=["a", "b", "c"],
    init_coord=np.array([0.1, 0.1, 0.1], dtype=np.float64),
    reference=(
        'Sprott, J. C. "Some simple chaotic flows", Physical Review E, 50(2), R647-R650, 1994.'
    ),
    plot_lims={"xlim": (-6.0, 6.0), "ylim": (-4.0, 4.0), "zlim": (-6.0, 5.0)},
)
def sprott_b(state: Vector, params: Vector) -> Vector:
    """
    Sprott case B system.
    """
    x, y, z = state
    a, b, c = params
    dx = a * y * z
    dy = x - b * y
    dz = c - x * y
    return np.array([dx, dy, dz], dtype=np.float64)
```

The registry JIT-compiles the function, so `@njit` is not needed. `params` follows the same order as `param_names`, and the state is always 3D.

Then add the module to the imports in [src/attractors/systems/\_\_init\_\_.py](src/attractors/systems/__init__.py), otherwise it won't be registered.

#### 3. Parameter Guidelines

- Use literature values when available
- Ensure stable, chaotic behavior
- Avoid overflow, underflow, or fixed-point convergence
- Test with different step sizes (`dt`)
- Verify initial conditions lead to bounded attractors

#### 4. Add Tests

The tests in [tests/systems/test_systems.py](tests/systems/test_systems.py) run for every registered system, so new systems are included automatically.

To check for chaotic behavior, compare two trajectories with slightly different initial coordinates:

```python
from dataclasses import replace

import numpy as np

from attractors import SolverRegistry, SystemRegistry, integrate_system

system = SystemRegistry.get("sprott_b")
nudged = replace(system, init_coord=system.init_coord + 1e-8)
solver = SolverRegistry.get("rk4")

first, _ = integrate_system(system, solver, steps=20000, dt=0.01)
second, _ = integrate_system(nudged, solver, steps=20000, dt=0.01)

print("Finite:", np.all(np.isfinite(first)))
print("Range:", first.min(axis=0), first.max(axis=0))  # useful for plot_lims
print("Largest separation:", np.linalg.norm(first - second, axis=1).max())
```

#### 5. Update Documentation

Add your system to the table in [docs/guides/systems.md](docs/guides/systems.md#available-systems).

## Contributing New Solvers

New numerical integration methods are welcome:

1. Create solver in [src/attractors/solvers/](src/attractors/solvers/)
2. Register in `SolverRegistry`, which also JIT-compiles it
3. Add it to the imports and `__all__` in [src/attractors/solvers/\_\_init\_\_.py](src/attractors/solvers/__init__.py)
4. Add it to [tests/solvers/test_solvers.py](tests/solvers/test_solvers.py), along with accuracy tests against known solutions

```python
from __future__ import annotations

from attractors.solvers.registry import SolverRegistry
from attractors.type_defs import SystemCallable, Vector


@SolverRegistry.register("midpoint")
def midpoint(system_func: SystemCallable, state: Vector, params: Vector, dt: float) -> Vector:
    """
    Explicit midpoint integration scheme.
    """
    k1 = system_func(state, params)
    result: Vector = state + dt * system_func(state + dt * k1 / 2, params)
    return result
```

Only fixed-step solvers are supported currently.

## Contributing Themes

Add new color themes by editing [src/attractors/themes/viz_themes.json](src/attractors/themes/viz_themes.json):

```json
{
  "theme_name": {
    "background": "#1c1e26",
    "foreground": "#e95378",
    "colors": ["#e95378", "#25b0bc", "#27d797", "#b877db", "#fab795"]
  }
}
```

`colors` can also be the name of a matplotlib colormap.

Ensure sufficient contrast between colors.

## Code Standards

### Style & Conventions

- **Format/Lint**: Ruff (enforced in CI)
- **Type hints**: Required for public APIs (must pass `mypy src/`)
- **Docstrings**: Google style for public functions/classes
- **Naming**: Systems/solvers use `snake_case`, classes use `PascalCase`
- **Imports**: Include `from __future__ import annotations`

### Performance

- Systems and solvers are JIT-compiled, so use only features supported by Numba
- Avoid Python loops in hot paths; prefer NumPy vectorization

### Testing

All contributions need tests:
- **Systems**: Included automatically once registered
- **Solvers**: Accuracy tests against known solutions

```bash
uv run pytest                              # All tests
uv run pytest --cov                        # With coverage
uv run pytest tests/systems -k lorenz       # Specific system
```

## Submitting Changes

1. **Create a branch**: `git checkout -b feature/new-attractor-name`
2. **Make changes**: Write code, add tests, update docs
3. **Verify quality**:
   ```bash
   uv run ruff format && uv run ruff check --fix . && uv run mypy src/ && uv run pytest
   ```
4. **Commit**: `git commit -m "Add <attractor_name>"`
5. **Push and create PR**: `git push origin feature/new-attractor-name`

Use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md) when opening your PR. CI must pass (lint, type check, tests). Maintainers will review and merge once approved.

## Questions?

- **Bugs/Issues**: [GitHub Issues](https://github.com/vdesmond/attractors/issues)
- **Documentation**: [attractors.vdesmond.com](https://attractors.vdesmond.com/)

Be respectful, constructive, and collaborative. Thank you for contributing! 🦋
