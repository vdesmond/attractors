<a name="v2.1.0"></a>
# [attractors v2.1.0](https://github.com/vdesmond/attractors/releases/tag/v2.1.0) - December 2026

## Breaking Changes
- `integrate_system` returns trajectories that start at the initial state. They used to start one step later
- `SystemRegistry.get` returns a new copy each time, so changing a system no longer affects later calls
- Plotters raise an error for invalid arguments when they are created

## Fixes
- Corrected the `rk5` coefficients. Results from `rk5` will differ from earlier versions
- `color_by` now works in animated plots
- Animated plots no longer leave gaps between segments or rotate more than once per frame
- Static and animated plots include the last points of the trajectory
- Downsampling gives the same result every time

## Other Changes
- Support for newer versions of numpy, including on Python 3.14
- Removed `setuptools` as a dependency
- `integrate_system` logs at debug level

[Changes][v2.1.0]


<a name="v2.0.0"></a>
# [attractors v2.0.0](https://github.com/vdesmond/attractors/releases/tag/2.0.0) - January 2025

# Announcements
A complete rewrite of the attractors package. Read my quick note on the migration [here](https://attractors.vdesmond.com/#creators-note)!

## Breaking Changes
- Complete restructuring from v1.x - not backwards compatible
- Removed CLI support (may be reintroduced in future versions)
- Changed main API interface to use registry pattern instead of class-based approach
- Migrated visualization system to use dedicated plotter classes (though it is still on top of matplotlib)

## Features & Architecture
- High-performance numerical solving with Numba JIT compilation
- Registry system for systems, solvers and themes enabling easy extensibility
- Robust visualization system with static and animated plotters
- Advanced trajectory processing with downsampling and color mapping
- Support for both JIT and non-JIT execution paths
- Modern type hints throughout codebase
- Comprehensive test suite including numerical stability tests (still in progress)
- Better documentation (still in progress)

[Changes][v2.0.0]


<a name="1.4.0"></a>
# [attractors v1.4.0 (1.4.0)](https://github.com/vdesmond/attractors/releases/tag/1.4.0) - 31 Jul 2021

# Announcements
* Minor release introducing documentation and added features

# Changes
* Added 3 new attractors: Newton-Leipnik, Rucklidge and Shimizu-Morioka (Thanks @Sarath-24)
* `index` is now a kwarg for `plot` methods
* Added **docstrings**
* Added type hints
* Set-up documentation with Sphinx-Napolean (Google Style) and ReadTheDocs
* Renamed attractors: Aizawa -> Langford, Chen Celikovsky -> Chen LU, Thomas Cyclically Symmetric -> Thomas
* Added tests for video generation with FFMPEG and colormaps

[Changes][1.4.0]


<a name="1.3.0"></a>
# [attractors v1.3.0 (1.3.0)](https://github.com/vdesmond/attractors/releases/tag/1.3.0) - 20 Jul 2021

# Announcements
* Minor release with breaking changes (not backwards compatible)

# Changes
* DES methods now return a generator instead of an `Attractor` instance
* X, Y, Z attributes of the `Attractor` are now single-valued floats instead of lists
* Modified plotting and animation methods to support generators
* Removed slice method
* (Dev) Coverage tests

[Changes][1.3.0]


<a name="1.2.0"></a>
# [attractors v1.2.0 (1.2.0)](https://github.com/vdesmond/attractors/releases/tag/1.2.0) - 15 Jul 2021

# Announcements
* Minor version bump adding 2 new attractors

# Changes
* Added 2 new attractors : Dequan Li and Yu Wang
* Removed legacy animate functions `animate_gradient()` and `animate_sim()`
* Added kwargs to control gradient axis, elevation and azimuth rate.
* Added line and point kwargs to pass to matplotlib
* Tweaked default params for multiple attractors
* Minor bugfixes

[Changes][1.2.0]


<a name="1.1.1"></a>
# [attractors v1.1.1 (1.1.1)](https://github.com/vdesmond/attractors/releases/tag/1.1.1) - 09 Jul 2021

# Announcements
* Patch 1.1.1 for parser rewrite

# Changes
* parser rewrite based on Attractor class
* parametrized testing (pytest)

[Changes][1.1.1]


<a name="1.1.0"></a>
# [attractors v1.1.0 (1.1.0)](https://github.com/vdesmond/attractors/releases/tag/1.1.0) - 07 Jul 2021

# Announcements
*  Update of attractors package with various new features and bugfixes

# Changes
* Completely overhauled attractor class for modularity
* Pooling update_func() for figure with pathos
* New methods for setting various params independently
* Included plotting methods
* Bugfixes and minor QoL changes



[Changes][1.1.0]


<a name="1.0.0"></a>
# [attractors v1.0.0 (1.0.0)](https://github.com/vdesmond/attractors/releases/tag/1.0.0) - 03 Jul 2021

# Announcements
* First major release of attractors package

# Changes
* Rewrite of animate functions
* New attractor module
* Live gradient plotting

[Changes][1.0.0]


[v2.1.0]: https://github.com/vdesmond/attractors/compare/v2.0.2...v2.1.0
[v2.0.0]: https://github.com/vdesmond/attractors/compare/1.4.1...v2.0.0
[1.4.0]: https://github.com/vdesmond/attractors/compare/1.3.0...1.4.0
[1.3.0]: https://github.com/vdesmond/attractors/compare/1.2.0...1.3.0
[1.2.0]: https://github.com/vdesmond/attractors/compare/1.1.1...1.2.0
[1.1.1]: https://github.com/vdesmond/attractors/compare/1.1.0...1.1.1
[1.1.0]: https://github.com/vdesmond/attractors/compare/1.0.0...1.1.0
[1.0.0]: https://github.com/vdesmond/attractors/tree/1.0.0

 <!-- Generated by changelog-from-release -->
