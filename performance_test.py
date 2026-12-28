
import requests
import time
from concurrent.futures import ThreadPoolExecutor

URL = "http://127.0.0.1:8000/images/validate"
IMAGE = "test_images/4000x3000.jpg"


def upload_image(_):
    start = time.perf_counter()

    with open(IMAGE, "rb") as file:
        response = requests.post(
            URL,
            files={"file": ("image.jpg", file, "image/jpeg")},
            timeout=60
        )

    elapsed = time.perf_counter() - start
    return response.status_code, elapsed


for workers in [100]:

    print(f"\nTesting {workers} concurrent uploads")

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(
            executor.map(upload_image, range(workers))
        )

    total = time.perf_counter() - start

    for status, elapsed in results:
        print(f"Status: {status}, Time: {elapsed:.3f}s")

    print(f"Total batch time: {total:.3f}s")
