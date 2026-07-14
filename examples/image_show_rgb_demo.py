from pathlib import Path

from src.io import load_image
from src.visualization.display import show_rgb


def main():

    image_path = Path("../assets/images/smarties.png")

    image = load_image(image_path)

    show_rgb(
        image,
        title="Smarties Image"
    )


if __name__ == "__main__":
    main()