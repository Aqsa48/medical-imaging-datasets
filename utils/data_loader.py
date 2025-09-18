import os
import cv2
import numpy as np

def load_images_from_folder(folder, extensions=('.png', '.jpg', '.jpeg')):
    images = []
    filenames = []
    for filename in sorted(os.listdir(folder)):
        if filename.lower().endswith(extensions):
            path = os.path.join(folder, filename)
            img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            if img is None:
                continue
            images.append(img)
            filenames.append(filename)
    return images, filenames

if __name__ == '__main__':
    imgs, names = load_images_from_folder('datasets/sample_dataset/images/Train')
    print('Loaded', len(imgs), 'images:', names)
