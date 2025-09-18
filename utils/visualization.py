import matplotlib.pyplot as plt
import numpy as np

def show_image(img, title=None):
    plt.figure(figsize=(4,4))
    if img.ndim == 2:
        plt.imshow(img, cmap='gray')
    else:
        # OpenCV uses BGR
        plt.imshow(img[..., ::-1])
    if title:
        plt.title(title)
    plt.axis('off')
    plt.show()
