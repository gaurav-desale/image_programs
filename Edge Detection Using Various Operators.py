import cv2
import matplotlib.pyplot as plt

img = cv2.imread("../img_1.png", 0)

# Sobel
sobel = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)

# Laplacian
laplacian = cv2.Laplacian(img, cv2.CV_64F)

# Canny
canny = cv2.Canny(img, 100, 200)

plt.subplot(221)
plt.title("Original")
plt.imshow(img, cmap="gray")
plt.axis("off")

plt.subplot(222)
plt.title("Sobel")
plt.imshow(abs(sobel), cmap="gray")
plt.axis("off")

plt.subplot(223)
plt.title("Laplacian")
plt.imshow(abs(laplacian), cmap="gray")
plt.axis("off")

plt.subplot(224)
plt.title("Canny")
plt.imshow(canny, cmap="gray")
plt.axis("off")

plt.show()
