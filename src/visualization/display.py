import matplotlib.pyplot as plt 
import numpy as np 

def show_rgb (
        image: np.ndarray,
        title: str = 'Image'
) -> None: 
    
    font_properties_title = {'family': 'Impact', 'color': "#333030","size":"28", 'weight': 'bold'} 

    plt.figure(figsize=(8,6))
    plt.imshow(image[...,::-1])
    plt.title(title, fontdict=font_properties_title)
    plt.axis('off')
    plt.show()