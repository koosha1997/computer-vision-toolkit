from pathlib import Path

from src.io.image_io import load_image


def test_load_image():

    img = load_image(
        Path("assets/images/smarties.png")
    )

    assert img is not None
    assert len(img.shape) == 3