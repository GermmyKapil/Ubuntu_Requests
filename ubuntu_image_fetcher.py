import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    try:
        # Ensure folder exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Add headers to mimic a browser
        headers = {"User-Agent": "Mozilla/5.0"}

        # Get image response
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check if response is an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return None

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename or extension, create one
        if not filename or "." not in filename:
            ext = content_type.split("/")[-1] or "jpg"
            filename = f"downloaded_image.{ext}"

        # Avoid duplicates using a hash of the content
        file_hash = hashlib.md5(response.content).hexdigest()[:10]
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{file_hash}{ext}"

        # Save image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.MissingSchema:
        print(f"✗ Invalid URL format: {url}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")
    return None


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print('"I am because we are." — Ubuntu Philosophy\n')

    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    # Clean and fetch each URL
    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\n✨ Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
