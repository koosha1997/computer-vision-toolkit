import cv2 as cv
import numpy as np
from pathlib import Path

from ..utils.image_info import print_image_info

def load_image(path: Path) -> np.ndarray:
    """
    Load an image from disk.

    Parameters
    ----------
    path : Path
        Path to the image.

    Returns
    -------
    np.ndarray
        Loaded image in BGR format.

    Raises
    ------
    FileNotFoundError
        If the image cannot be loaded.
    """
    img = cv.imread(str(path))

    if img is None:
        raise FileNotFoundError(f"Image not found: {path}")

    return img


def save_image(path: Path, image: np.ndarray) -> bool:
    """
    Save an image to disk.

    Parameters
    ----------
    path : Path
        Destination path.
    image : np.ndarray
        Image to save.

    Returns
    -------
    bool
        True if saved successfully.
    """
    return cv.imwrite(str(path), image)


if __name__ == "__main__":

    image_path = Path(input("Please enter image path: ").strip())

    img = load_image(image_path)

    print("\nImage Information")
    print("-" * 30)

    print_image_info(img)

    answer = input(
        "\nDo you want to save a copy of this image? (y/n): "
    ).strip().lower()

    if answer == "y":

        output_name = input(
            "Output filename (e.g. copy.png): "
        ).strip()

        output_path = Path(output_name)

        if save_image(output_path, img):
            print(f"\nImage saved successfully -> {output_path}")
        else:
            print("\nFailed to save image.")

    else:
        print("\nImage was not saved.")