import cv2
import numpy as np
import matplotlib.pyplot as plt
import os, pathlib

image_path = pathlib.Path(os.path.join(os.getcwd(), "Expt 2", "Images"))

img = cv2.imread(image_path / "pollen_washed_out.tif", cv2.IMREAD_GRAYSCALE)
r_min = np.min(img)
r_max = np.max(img)
img_contrast_stretched = ((img - r_min) * (255.0 / (r_max - r_min))).astype(np.uint8)

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title("Original Image")
plt.imshow(img, cmap="gray", vmin=0, vmax=255)
plt.axis("off")

plt.subplot(1, 2, 2)
plt.title("Contrast Stretched Image")
plt.imshow(img_contrast_stretched, cmap="gray", vmin=0, vmax=255)
plt.axis("off")

plt.tight_layout()
plt.show()
