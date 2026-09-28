import cv2
import numpy as np

img = cv2.imread("img.png")

# Color feature
mean_color = np.mean(img, axis=(0, 1))

# Texture feature
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
texture = np.std(gray)

print("Mean BGR Color:", mean_color)
print("Texture (Standard Deviation):", texture)