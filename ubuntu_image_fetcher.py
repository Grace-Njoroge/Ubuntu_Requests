import requests
import os
from urllib.parse import urlparse

def fetch_images():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Enter one or more image URLs (comma-separated): ").split(',')

    os.makedirs("Fetched_Images", exist_ok=True)

    headers = {
        'User-Agent': 'UbuntuImageFetcher/1.0 (contact@example.com)'
    }

    for url in urls:
        url = url.strip()
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            content_type = response.headers.get('Content-Type', '')
            if not content_type.startswith('image/'):
                print(f"✗ Skipped (Not an image): {url}")
                continue

            content_length = int(response.headers.get('Content-Length', 0))
            if content_length > 5 * 1024 * 1024:  # Limit: 5MB
                print(f"✗ Skipped (File too large): {url}")
                continue

            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
            filepath = os.path.join("Fetched_Images", filename)

            if os.path.exists(filepath):
                print(f"⚠️ Skipped (Already exists): {filename}")
                continue

            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An unexpected error occurred for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    fetch_images()
