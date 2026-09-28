import cv2
import matplotlib.pyplot as plt

img = cv2.imread("img.png")

# Restore image using median filter
restored = cv2.medianBlur(img, 5)

plt.subplot(121)
plt.title("Noisy Image")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.axis("off")

plt.subplot(122)
plt.title("Restored Image")
plt.imshow(cv2.cvtColor(restored, cv2.COLOR_BGR2RGB))
plt.axis("off")

plt.show()