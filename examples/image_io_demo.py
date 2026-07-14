from pathlib import Path 
from src.io import load_image, save_image

def main():
    image_path = Path('../assets/images/blox.jpg')

    image = load_image(image_path)

    save_image("../outputs/processed_images/test_io.jpg", image)
    print("Successfully image save.")


if __name__ == "__main__":
    main()