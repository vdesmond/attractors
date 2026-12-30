from __future__ import annotations

from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
import pytest

from attractors import AnimatedPlotter, StaticPlotter, SystemRegistry, ThemeManager


@pytest.fixture(autouse=True)
def close_figures():
    """Use a non-interactive backend and close figures after each test"""
    plt.switch_backend("agg")
    yield
    plt.close("all")


@pytest.fixture()
def trajectory():
    """Spiral whose length is not a multiple of num_segments"""
    t = np.linspace(0, 10, 999)
    return np.column_stack([t * np.sin(t), t * np.cos(t), t])


@pytest.fixture()
def plotter_args():
    return SystemRegistry.get("lorenz"), ThemeManager.get()


class TestPlotters:
    @pytest.mark.parametrize(
        "kwargs", [{"num_segments": 0}, {"color_cycles": 0}, {"color_by": "invalid"}]
    )
    def test_input_validation(self, plotter_args, kwargs):
        """Test that invalid options are rejected"""
        with pytest.raises(ValueError, match=next(iter(kwargs))):
            StaticPlotter(*plotter_args, **kwargs)

    def test_static_draws_last_point(self, plotter_args, trajectory):
        """Test that the end of the trajectory is not cut off"""
        plotter = StaticPlotter(*plotter_args).visualize(trajectory)
        x, y, z = plotter.ax.lines[-1].get_data_3d()
        np.testing.assert_array_equal([x[-1], y[-1], z[-1]], trajectory[-1])

    def test_animation_draws_whole_line(self, plotter_args, trajectory, tmp_path):
        """Test that the last frame reaches the end without gaps between segments"""
        plotter = AnimatedPlotter(*plotter_args).visualize(trajectory, speed=100)
        plotter.anim.save(tmp_path / "anim.gif", writer="pillow", dpi=20)
        lines = [np.transpose(line.get_data_3d()) for line in plotter.ax.lines]
        np.testing.assert_array_equal(lines[-1][-1], trajectory[-1])
        for line, next_line in pairwise(lines):
            np.testing.assert_array_equal(line[-1], next_line[0])

    def test_animation_color_by(self, plotter_args, trajectory):
        """Test that color_by changes the colors of an animation"""
        colors = []
        for color_by in ("time", "x"):
            plotter = AnimatedPlotter(*plotter_args, color_by=color_by).visualize(trajectory)
            plotter.fig.canvas.draw()
            colors.append([line.get_color() for line in plotter.ax.lines])
        assert not np.allclose(*colors)

    def test_animation_rotates_once_per_frame(self, plotter_args, trajectory):
        """Test that rotate_view is called once for each frame"""
        calls = []
        plotter = AnimatedPlotter(*plotter_args).visualize(trajectory, rotate_view=calls.append)
        plotter.fig.canvas.draw()
        calls.clear()
        plotter.anim._draw_frame(1)
        assert len(calls) == 1
