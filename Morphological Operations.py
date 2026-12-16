import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread("../img_3.png", 0)

kernel = np.ones((5, 5), np.uint8)

erosion = cv2.erode(image, kernel, iterations=1)

dilation = cv2.dilate(image, kernel, iterations=1)

opening = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)

closing = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)


plt.subplot(231)
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.xticks([])
plt.yticks([])

plt.subplot(232)
plt.imshow(erosion, cmap="gray")
plt.title("Erosion")
plt.xticks([])
plt.yticks([])

plt.subplot(233)
plt.imshow(dilation, cmap="gray")
plt.title("Dilation")
plt.xticks([])
plt.yticks([])

plt.subplot(234)
plt.imshow(opening, cmap="gray")
plt.title("Opening")
plt.xticks([])
plt.yticks([])

plt.subplot(235)
plt.imshow(closing, cmap="gray")
plt.title("Closing")
plt.xticks([])
plt.yticks([])

plt.show()