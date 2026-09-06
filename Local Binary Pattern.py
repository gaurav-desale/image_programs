from matplotlib.pyplot import figure
from skimage import io, feature
import matplotlib.pyplot as plt
from skimage.util import img_as_int

image = io.imread("img.png", as_gray = True)

# converts float iamge to 8 bit integer image
I =img_as_int(image)

# apply local binary pattern (LBP) ( texture method )
lbp = feature.local_binary_pattern( I , P=8 , R= 1 , method="uniform" ) # P = neibhours
plt.figure(figsize=(10,5))

# display the original and local binary pattern result
plt.subplot(121)
plt.title("original image")
plt.imshow(I, cmap="gray")

plt.subplot(122)
plt.title("LBP")
plt.imshow(lbp, cmap="gray")

plt.show()

# in local binary pattern :
# center pixel value is less than diagona value then diagonal replace with 1
# center value > diagonal value = 0