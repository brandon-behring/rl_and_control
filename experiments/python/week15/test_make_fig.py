"""The ch15 figure draws every quantity at the step of the state that it belongs to.

The numbers in the figure are pinned by the "ch15 figure run" testset of
``experiments/julia/week15/runtests.jl``. This file checks only the plotting, on synthetic
data, so it does not need Julia.

Run::

    PYTHONPATH=. pytest experiments/python/week15/test_make_fig.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_fig import draw  # noqa: E402

pytestmark = pytest.mark.tier2  # lays out one figure, which takes longer than a tier-1 test may


def test_value_input_and_terminal_cost_share_the_step_axis() -> None:
    # V[k] = V_N(x_k), U[k] and x_k' P x_k belong to the same state, so all start at k = 0.
    data = {
        "P": np.eye(2),
        "c": 1.0,
        "V": np.array([9.0, 6.0, 4.0]),
        "U": np.array([-1.0, 1.0, 0.25]),
        "x1": np.array([2.0, 1.5, 1.0, 0.5]),
        "x2": np.array([1.0, 0.5, 0.0, 0.0]),
        "lyap": np.array([5.0, 2.5, 1.0, 0.25]),
    }
    fig = draw(data)
    _, ax = fig.axes
    curves = {line.get_label(): line.get_xydata() for line in ax.get_lines()}
    value = next(xy for label, xy in curves.items() if "V_N" in label)
    terminal = next(xy for label, xy in curves.items() if "P x_k" in label)
    assert np.array_equal(value, [[0, 9.0], [1, 6.0], [2, 4.0]])
    assert np.array_equal(terminal, [[0, 5.0], [1, 2.5], [2, 1.0], [3, 0.25]])
    to_data = ax.transData.inverted()
    shaded = sorted(patch.get_extents().transformed(to_data).x0 + 0.5 for patch in ax.patches)
    assert shaded == pytest.approx([0.0, 1.0])  # |u| = 1 at steps 0 and 1 only
    plt.close(fig)
