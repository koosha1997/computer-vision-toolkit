import numpy as np

from src.transforms.resize import resize_image


def test_resize_image():

    image = np.zeros(
        (100, 200, 3),
        dtype=np.uint8
    )

    resized = resize_image(
        image,
        width=50,
        height=25
    )

    assert resized.shape == (25, 50, 3)