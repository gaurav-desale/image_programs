import cv2
import matplotlib.pyplot as plt

# Read an input image
img = cv2.imread("img_2.png")

# Convert image to grayscale
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(8, 7))

# Display original grayscale image
plt.subplot(221)
plt.title("WARHAMMER")
plt.imshow(img_gray, cmap="gray")
plt.axis("off")

# Calculate histogram of original image
histogram1 = cv2.calcHist(    [img_gray], [0], None, [256], [0, 256])

# Display original histogram
plt.subplot(222)
plt.title("WARHAMMER Histogram")
plt.plot(histogram1)
plt.xlabel("Intensity Value")
plt.ylabel("Pixel Count")

# Histogram equalization
eq_img = cv2.equalizeHist(img_gray)

# Display equalized image
plt.subplot(223)
plt.title("Equalized Image")
plt.imshow(eq_img, cmap="gray")
plt.axis("off")

# Calculate histogram of equalized image
histogram2 = cv2.calcHist(    [eq_img], [0], None, [256], [0, 256])

# Display equalized histogram
plt.subplot(224)
plt.title("Equalized Histogram")
plt.plot(histogram2)
plt.xlabel("Intensity Value")
plt.ylabel("Pixel Count")

plt.show()