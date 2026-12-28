import requests
from pathlib import Path


def download_avatar(url):
    response = requests.get(url, timeout=10)

    # Check that the request succeeded (status code 200)
    response.raise_for_status()

    folder = Path(__file__).parent
    file_path = folder / "downloaded_image.jpg"

    # Write the raw bytes to a local file
    with open(file_path, "wb") as file:
        file.write(response.content)

    print("Avatar downloaded successfully!")

    return file_path
