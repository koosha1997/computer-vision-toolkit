from pathlib import Path

from src.io import load_image, save_image
from src.transforms.resize import resize_image
from src.visualization.display import show_rgb
from src.utils.image_info import print_image_info


def main():

    image_path = Path("../assets/images/smarties.png")

    image = load_image(image_path)

    resized = resize_image(
        image,
        width=image.shape[1] // 2,
        height=image.shape[0] // 2
    )

    print("Original Shape:")
    print_image_info(image)
    print("-"*50)
    print("Resized Shape :")
    print_image_info(resized)

    show_rgb(
        image,
        title="Original Image"
    )

    show_rgb(
        resized,
        title="Resized Image"
    )

    save_image(
        Path("../outputs/processed_images/resized_smarties.png"),
        resized
    )

    print("Image saved to outputs/processed_images/resized_smarties.png")


if __name__ == "__main__":
    main()