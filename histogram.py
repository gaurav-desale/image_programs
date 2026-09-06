import cv2
import matplotlib.pyplot as plt

# read an input image
img = cv2.imread("img_2.png", cv2.IMREAD_GRAYSCALE)

plt.figure(figsize = (8, 7) )
plt.subplot(221)
plt.title("WARHAMMERS")
plt.imshow(img ,cmap="gray") # color mapping  = gray

# calculate the histogram
histogram1 = cv2.calcHist([img] , [0] , None , [256] , [0,256] )

# plot the original histogram
plt.subplot(222)
plt.title("WARHAMMER histogram")
plt.plot(histogram1)
plt.xlabel("intencity value")
plt.ylabel("pixel values")

# histogram equalization of image
eq_img = cv2.equalizeHist(img)
plt.subplot(223)
plt.title("equalize image")
plt.imshow(eq_img , cmap = "gray")

# plot the equalize histogram
histogram2 = cv2.calcHist([eq_img] , [0] , None , [256] , [0,256])
plt.subplot(224)
plt.title("equalize histogram")
plt.plot(histogram2)
plt.xlabel("intencity value")
plt.ylabel("pixel value")
plt.show()