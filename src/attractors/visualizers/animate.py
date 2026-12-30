from __future__ import annotations

import math
import typing
from collections.abc import Callable, Sequence
from typing import Any, TypedDict

import matplotlib.animation as animation
import numpy as np
from mpl_toolkits.mplot3d import Axes3D  # type: ignore[import-untyped]
from mpl_toolkits.mplot3d.art3d import Line3D  # type: ignore[import-untyped]

from attractors.type_defs import Vector
from attractors.visualizers.base import BasePlotter


class AnimatedVisualizeKwargs(TypedDict, total=False):
    """
    Type definition for animation visualization parameters.

    Attributes:
        speed (int): Speed multiplier for animation
        interval (int): Animation interval in milliseconds
        rotate_view (Callable[[Axes3D], None]): Function to rotate view in each frame
        line_kwargs (dict[str, Any]): Additional arguments for matplotlib line plots
        anim_kwargs (dict[str, Any]): Additional arguments for matplotlib animation
    """

    speed: int
    interval: int
    rotate_view: Callable[[Axes3D], None] | None
    line_kwargs: dict[str, Any] | None
    anim_kwargs: dict[str, Any] | None


class AnimatedPlotter(BasePlotter):
    def visualize_impl(
        self,
        trajectory: Vector,
        **kwargs: AnimatedVisualizeKwargs,
    ) -> AnimatedPlotter:
        """
        Create an animation showing trajectory evolution over time with
        colored segments.

        Args:
            trajectory (Vector): Trajectory points to visualize
            **kwargs (AnimatedVisualizeKwargs): Animation parameters. Refer to attributes of AnimatedVisualizeKwargs.
        Returns:
            AnimatedPlotter: Self reference for method chaining
        """  # noqa: E501
        self.speed = typing.cast(int, kwargs.get("speed", 20))
        self.line_kwargs = typing.cast(dict[str, Any], kwargs.get("line_kwargs", {})) or {}
        self.anim_kwargs = typing.cast(dict[str, Any], kwargs.get("anim_kwargs", {})) or {}
        interval = typing.cast(int, kwargs.get("interval", 1))
        rotate_view = typing.cast(Callable[[Axes3D], None] | None, kwargs.get("rotate_view"))

        self._setup_plot()
        bounds = np.linspace(0, len(trajectory), self.num_segments + 1, dtype=int)
        color_values = self._get_color_values(trajectory)
        colors = self.theme.colormap(color_values[bounds[:-1]])
        lines: list[Line3D] = [
            self.ax.plot([], [], [], "-", c=color, **self.line_kwargs)[0] for color in colors
        ]

        def init() -> list[Line3D]:
            for line in lines:
                line.set_data_3d([], [], [])
            return lines

        def update(frame: int) -> Sequence[Line3D]:
            frame = frame * self.speed

            for i in range(self.num_segments):
                if bounds[i] <= frame:
                    start_idx = bounds[i]
                    end_idx = min(bounds[i + 1], frame) + 1
                    lines[i].set_data_3d(
                        trajectory[start_idx:end_idx, 0],
                        trajectory[start_idx:end_idx, 1],
                        trajectory[start_idx:end_idx, 2],
                    )

            if rotate_view is not None:
                rotate_view(self.ax)

            return lines

        self.anim = animation.FuncAnimation(
            self.fig,
            update,
            init_func=init,
            frames=math.ceil((len(trajectory) - 1) / self.speed) + 1,
            interval=interval,
            **self.anim_kwargs,
        )

        return self
