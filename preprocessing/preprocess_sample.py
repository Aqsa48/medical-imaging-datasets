import os
import cv2

def resize_images(input_folder, output_folder, size=(256,256)):
    os.makedirs(output_folder, exist_ok=True)
    for fname in os.listdir(input_folder):
        path = os.path.join(input_folder, fname)
        img = cv2.imread(path)
        if img is None:
            continue
        img_resized = cv2.resize(img, size)
        cv2.imwrite(os.path.join(output_folder, fname), img_resized)

if __name__ == '__main__':
    resize_images('datasets/sample_dataset/images/Train', 'datasets/sample_dataset/images/Train_resized')
