""""
# spatial domain filtering using smoothing
import cv2
import matplotlib.pyplot as plt

I = cv2.imread("img.png")
plt.figure(figsize= ( 8,6 ) )
plt.subplot(221)
plt.imshow(I)
plt.title("Original")
plt.axis("off")

# average filter
blur = cv2.blur(I,(35,35))
plt.subplot(222)
plt.imshow(blur)
plt.title("Averaging filter")
plt.axis("off")

# gaussian filter
GB = cv2.GaussianBlur(I,(9,9),9)
plt.subplot(223)
plt.imshow(GB)
plt.title("Gaussian filter")
plt.axis("off")

#median filter
med = cv2.medianBlur(I,5)
plt.subplot(224)
plt.imshow(med)
plt.title("Median filter")
plt.axis("off")

plt.show()

"""

# RGB FORMAT
import cv2
import matplotlib.pyplot as plt

# BGR format to RGB
I = cv2.imread("img.png")
I = cv2.cvtColor(I, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(8, 6))

plt.subplot(221)
plt.imshow(I)
plt.title("Original")
plt.axis("off")

# Average filter
blur = cv2.blur(I, (35, 35))
plt.subplot(222)
plt.imshow(blur)
plt.title("Averaging Filter")
plt.axis("off")

# Gaussian filter
GB = cv2.GaussianBlur(I, (5, 5), 11)
plt.subplot(223)
plt.imshow(GB)
plt.title("Gaussian Filter")
plt.axis("off")

# Median filter
med = cv2.medianBlur(I, 9)
plt.subplot(224)
plt.imshow(med)
plt.title("Median Filter")
plt.axis("off")

plt.show()
