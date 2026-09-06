"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("img.png")
cv2.imshow("Original", image)
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
kernel1 = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

kernel2 = np.array([
    [-1, -1, -1],
    [-1,  9, -1],
    [-1, -1, -1]
])

sharpened1 = cv2.filter2D(image, -1, kernel1)
sharpened2 = cv2.filter2D(image, -1, kernel2)

cv2.imshow("Original", image)
cv2.imshow("Sharpened 1", sharpened1)
cv2.imshow("Sharpened 2", sharpened2)

cv2.waitKey(0)

"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

# BGR to RGB
image = cv2.imread("img.png")
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Sharpening kernels
kernel1 = np.array([  [0, -1, 0]  ,  [-1, 5, -1]  ,  [0, -1, 0]  ])
kernel2 = np.array([  [-1, -1, -1]  ,  [-1,  9, -1]  ,  [-1, -1, -1] ])
kernel3 = np.array([  [-4, -4, -4]  ,  [-4,  37, -4]  ,  [-4, -4, -4] ])

# Apply sharpening
sharpened1 = cv2.filter2D(image, -1, kernel1)
sharpened2 = cv2.filter2D(image, -1, kernel2)
sharpened3 = cv2.filter2D(image, -1, kernel3)

plt.figure(figsize=(12, 5))

plt.subplot(221)
plt.imshow(image)
plt.title("Original")
plt.axis("off")

plt.subplot(222)
plt.imshow(sharpened1)
plt.title("Sharpened 1")
plt.axis("off")

plt.subplot(223)
plt.imshow(sharpened2)
plt.title("Sharpened 2")
plt.axis("off")

plt.subplot(224)
plt.imshow(sharpened3)
plt.title("Sharpened 3")
plt.axis("off")

plt.show()