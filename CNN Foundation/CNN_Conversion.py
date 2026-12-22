from PIL import Image

img = Image.open("digit.png")
print(img.size)                   # No. of pixels in image

img = img.convert("L")            # Convert in greyscale
img = img.resize((28,28))         # Resize 1024x1024 image in 28x28

img.save("digit_28x28.png")
print(img.size)