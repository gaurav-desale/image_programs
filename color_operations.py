import cv2
import matplotlib.pyplot as plt

img = cv2.imread("img.png")

plt.subplot(231)
plt.title("WARHAMMER")
plt.imshow(img)
plt.axis("off")

# using cv2.COLOR_BGR2GRAY color space
gray_img = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY )
plt.subplot(232)
plt.title("GRAY WARHAMMER")
plt.imshow(gray_img)
plt.axis("off")

# using cv2.COLOR_BGR2HSV color space
hsv_img = cv2.cvtColor(img , cv2.COLOR_BGR2HSV ) #HSV , HSI = Heu(actual color), Saturation(amount of white light mixed),  Value, intencity
plt.subplot(233)
plt.title("HSV WARHAMMER")
plt.imshow(hsv_img)
plt.axis("off")

# using cv2.COLOR_BGR2RGB color space
rgb_img = cv2.cvtColor(img , cv2.COLOR_BGR2RGB )
plt.subplot(234)
plt.title("RGB WARHAMMER")
plt.imshow(rgb_img)
plt.axis("off")

# using cv2.COLOR_BGR2LAB color space
lab_img = cv2.cvtColor(img , cv2.COLOR_BGR2LAB )
plt.subplot(235)
plt.title("LAB WARHAMMER")
plt.imshow(lab_img)
plt.axis("off")

plt.show()
