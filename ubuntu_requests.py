import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def file_already_exists(filepath):
    return os.path.exists(filepath)

def download_image(url, save_dir="Fetched_Images"):
    try:
        # Fetch the image with basic precautions
        headers = {
            "User-Agent": "Ubuntu Image Fetcher - Learning Project"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Check Content-Type to make sure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping URL (not an image): {url}")
            return

        # Create directory if needed
        os.makedirs(save_dir, exist_ok=True)

        # Generate file path
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Prevent downloading duplicates using hash
        file_hash = hashlib.md5(response.content).hexdigest()
        if os.path.exists(filepath):
            existing_hash = hashlib.md5(open(filepath, 'rb').read()).hexdigest()
            if file_hash == existing_hash:
                print(f"⚠ Duplicate detected, skipping: {filename}")
                return

        # Save the image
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

    urls = input("Please enter image URLs (separated by commas): ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            download_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
