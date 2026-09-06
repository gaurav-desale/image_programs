from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd=r'/opt/homebrew/bin/tesseract'
image = Image.open("img_5.png")
image.save("img_5.png")
text = pytesseract.image_to_string(image)
print("extracted string is :", text)