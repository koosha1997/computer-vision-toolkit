import numpy as np
import matplotlib.pyplot as plt

from src.visualization.display import show_rgb


def test_show_rgb(monkeypatch):

    image = np.zeros(
        (100, 200, 3),
        dtype=np.uint8
    )

    calls = []

    def mock_show():
        calls.append(True)

    monkeypatch.setattr(plt, "show", mock_show)

    show_rgb(
        image,
        title="Test Image"
    )

    assert len(calls) == 1