import cv2
import matplotlib.pyplot as plt

# load the image in grayscale form
image = cv2.imread("img.png", cv2.IMREAD_GRAYSCALE)

# global thresholding           _, is used to avoid the threshold value ( doesnot show the threshold value with the help of _, )
t1 , global_thresh = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)

#adaptive thresholding
adaptive_thresh = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY , 199 , 5)

# otsu's thresholding
t2, otsu_thresh = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# display the result
print("global threshold value : ",t1)
print("otsu's threshold value : ",t2)

plt.figure(figsize=(10,8))

plt.subplot(221)
plt.imshow(image, cmap="gray")
plt.title("original image")
plt.axis("off")

plt.subplot(222)
plt.imshow(global_thresh, cmap="gray")
plt.title("global threshold")
plt.axis("off")

plt.subplot(223)
plt.imshow(adaptive_thresh, cmap="gray")
plt.title("adaptive threshold")
plt.axis("off")

plt.subplot(224)
plt.imshow(otsu_thresh, cmap="gray")
plt.title("otsu threshold")
plt.axis("off")

plt.show()