import cv2
import pytesseract

# Read image
img = cv2.imread("img_5.png")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Character / text recognition
text = pytesseract.image_to_string(gray)

print("Recognized Text:")
print(text)