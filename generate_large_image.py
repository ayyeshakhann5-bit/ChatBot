
from PIL import Image
import numpy as np

sizes = [
    (6000, 4000),
    (8000, 6000),
    (10000, 8000),
    (12000, 9000)
]

for width, height in sizes:
    print(f"Generating {width}x{height}")

    pixels = np.random.randint(
        0, 256,
        (height, width, 3),
        dtype=np.uint8
    )

    image = Image.fromarray(pixels)
    image.save(
        f"test_images/{width}x{height}.jpg",
        quality=95
    )

    print("Saved successfully")
