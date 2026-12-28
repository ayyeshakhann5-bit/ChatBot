from PIL import Image

width = 50000
height = 48000

image = Image.new("RGB", (width, height), (120, 150, 180))

image.save(
    "test_images/50000x48000_small.jpg",
    quality=85,
    optimize=True
)

print("Image generated successfully")