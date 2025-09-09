import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url, downloaded_hashes):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with safe headers
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (+https://ubuntu.com)",
            "Accept": "image/*"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check HTTP headers to ensure content is an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"

        # Prevent duplicates by hashing content
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in downloaded_hashes:
            print(f"✗ Duplicate skipped: {filename}")
            return
        downloaded_hashes.add(file_hash)

        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user (comma-separated)
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    downloaded_hashes = set()
    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url, downloaded_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
