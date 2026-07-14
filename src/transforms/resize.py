import cv2 as cv 
import numpy as np 


import cv2 as cv
import numpy as np


def resize_image(
    image: np.ndarray,
    width: int,
    height: int
) -> np.ndarray:

    return cv.resize(
        image,
        (width, height),
        interpolation=cv.INTER_AREA
    )