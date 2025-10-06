from PIL import Image
import numpy as np

im = Image.open('good god another cube/pixepel.png')
rgb_im = im.convert('RGB')
r, g, b = rgb_im.getpixel((3, 3))

print(r, g, b)

