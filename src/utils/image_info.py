import numpy as np


def print_image_info(image: np.ndarray) -> None:
    """
    Print basic information about an image.

    Parameters
    ----------
    image : np.ndarray
        Input image.
    """
    print(f"Shape    : {image.shape}")
    print(f"Height   : {image.shape[0]}")
    print(f"Width    : {image.shape[1]}")

    if len(image.shape) == 3:
        print(f"Channels : {image.shape[2]}")

    print(f"Dtype    : {image.dtype}")