import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url, directory="Fetched_Images"):
    """Fetch a single image from a URL and save it locally."""
    try:
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)

        # Fetch the image with a User-Agent header (shows respect to servers)
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check content type (only allow images)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped {url} (Not an image, content type: {content_type})")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn't contain a filename
            filename = "downloaded_image.jpg"

        # Prevent duplicate images using hash
        file_hash = hashlib.md5(response.content).hexdigest()
        filename = f"{file_hash}_{filename}"

        filepath = os.path.join(directory, filename)

        # Check if file already exists (avoid duplicates)
        if os.path.exists(filepath):
            print(f"↻ Duplicate found, skipping: {filename}")
            return

        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting and sharing images\n")

    # Get multiple URLs from user
    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched. ✨")


if __name__ == "__main__":
    main()
