## Description

<!-- Provide a clear and concise description of your changes -->

## Type of Change

<!-- Check all that apply -->

- [ ] New attractor system
- [ ] New solver
- [ ] New theme
- [ ] Bug fix
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (please describe):

---

## For New Attractor Submissions

<!-- If you're adding a new attractor, please complete this section -->

### Attractor Information

**Name**: <!-- e.g., "Lorenz Attractor" -->

**System name in code**: <!-- e.g., "lorenz" (lowercase, snake_case) -->

### Validation Checklist

- [ ] System exhibits chaotic behavior (sensitive dependence on initial conditions)
- [ ] Trajectory is bounded (doesn't diverge to infinity)
- [ ] Default parameters produce stable, visually interesting results
- [ ] Tests added

### Visual Preview

<!-- Optional but encouraged: Include a screenshot or link to visualization -->

---

## General Checklist

<!-- All PRs should complete this section -->

- [ ] Code follows style guidelines (`uv run ruff format`, `uv run ruff check`)
- [ ] Type hints pass validation (`uv run mypy src/`)
- [ ] All tests pass locally (`uv run pytest`)
- [ ] Documentation updated (if applicable)
- [ ] No unnecessary files added (temporary files, IDE, AI configs, etc.)

---

**By submitting this PR, I confirm that my contribution is made under the terms of the MIT License.**
