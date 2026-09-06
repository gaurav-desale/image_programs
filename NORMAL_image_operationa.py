from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.pyplot import subplot

image = Image.open("img.png")

# image resizing
resizing = image.resize((300,400))

# image rotation
rotation = image.rotate(180)

# image crop
#width, height = image.size
#area = ( 0, 0, width/2, height/2)
cropping = image.crop( ( 300 , 30 , 1400 , 900) )     # ( left , top , right , bottom)

# display image
plt.figure(figsize=( 8, 5))

plt.subplot(221)
plt.title("original image")
plt.imshow(image)
plt.axis("off")

plt.subplot(222)
plt.title("resized image")
plt.imshow(resizing)
plt.axis("off")

plt.subplot(223)
plt.title("rotated image")
plt.imshow(rotation)
plt.axis("off")

plt.subplot(224)
plt.title("cropped image")
plt.imshow(cropping)
plt.axis("off")

plt.show()