import cv2
import pytesseract

# Read image
img = cv2.imread("img_1.png", cv2.IMREAD_GRAYSCALE)

# Convert to grayscale
#gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Character / text recognition
text = pytesseract.image_to_string(img)

print("Recognized Text:")
print(text)