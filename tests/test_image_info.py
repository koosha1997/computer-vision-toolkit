import numpy as np

from src.utils.image_info import print_image_info


def test_print_color_image_info(capsys):

    image = np.zeros(
        (100, 200, 3),
        dtype=np.uint8
    )

    print_image_info(image)

    captured = capsys.readouterr()

    assert "Shape    : (100, 200, 3)" in captured.out
    assert "Height   : 100" in captured.out
    assert "Width    : 200" in captured.out
    assert "Channels : 3" in captured.out
    assert "Dtype    : uint8" in captured.out


def test_print_gray_image_info(capsys):

    image = np.zeros(
        (100, 200),
        dtype=np.uint8
    )

    print_image_info(image)

    captured = capsys.readouterr()

    assert "Shape    : (100, 200)" in captured.out
    assert "Height   : 100" in captured.out
    assert "Width    : 200" in captured.out
    assert "Dtype    : uint8" in captured.out

    # Gray images do not have channels
    assert "Channels" not in captured.out