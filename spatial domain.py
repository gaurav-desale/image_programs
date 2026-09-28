import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("img.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 1. Average smoothing
average = cv2.blur(img, (5, 5))

# 2. Gaussian smoothing
gaussian = cv2.GaussianBlur(img, (5, 5), 0)

# 3. Sharpening filter 1
kernel1 = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])
sharp1 = cv2.filter2D(img, -1, kernel1)

# 4. Sharpening filter 2
kernel2 = np.array([
    [-2, -2, -2],
    [-2, 20, -2],
    [-2, -2, -2]
])
sharp2 = cv2.filter2D(img, -1, kernel2)

# Display
plt.figure(figsize=(10, 7))

plt.subplot(231)
plt.title("Original")
plt.imshow(img)
plt.axis("off")

plt.subplot(232)
plt.title("Average")
plt.imshow(average)
plt.axis("off")

plt.subplot(233)
plt.title("Gaussian")
plt.imshow(gaussian)
plt.axis("off")

plt.subplot(235)
plt.title("Sharpening 1")
plt.imshow(sharp1)
plt.axis("off")

plt.subplot(236)
plt.title("Sharpening 2")
plt.imshow(sharp2)
plt.axis("off")

plt.show()