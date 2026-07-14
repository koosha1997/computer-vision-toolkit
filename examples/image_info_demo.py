from pathlib import Path 

from src.io import load_image
from src.utils import print_image_info

def main(): 
    image_path = Path("../assets/images/smarties.png")

    image = load_image(image_path)

    print("\nImage Information")
    print("-"*40)

    print_image_info(image)

if __name__ == "__main__":
    main()