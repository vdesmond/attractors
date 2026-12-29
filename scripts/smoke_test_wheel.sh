#!/usr/bin/env bash
# Install the built wheel into a clean environment and use it from outside the
# repository, so that files missing from the package are caught before a release.
set -euo pipefail

wheels=("$(cd "${1:-dist}" && pwd)"/*.whl)
workdir="$(mktemp -d)"
trap 'rm -rf "$workdir"' EXIT

"${PYTHON:-python3}" -m venv "$workdir/venv"
"$workdir/venv/bin/python" -m pip install --quiet "${wheels[@]}"
cd "$workdir"
MPLBACKEND=Agg "$workdir/venv/bin/python" -I - <<'PY'
from importlib.metadata import version

import attractors

themes = attractors.ThemeManager.list_themes()
assert themes, "no themes were packaged"
attractors.ThemeManager.get()
attractors.integrate_system(
    attractors.SystemRegistry.get("lorenz"), attractors.SolverRegistry.get("rk4"), 100, 0.01
)
print(f"attractors {version('attractors')}: ok, {len(themes)} themes")
PY
