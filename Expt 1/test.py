import cv2
import os
import pathlib

image_path = pathlib.Path(os.path.join(os.getcwd(), "Expt 1", "Images"))

img = cv2.imread(image_path / "Nature.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

cv2.imshow("Grayscale image", cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY))
cv2.waitKey(0)
cv2.destroyAllWindows()