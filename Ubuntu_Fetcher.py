import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt the user for an image URL
    url = input("Enter the image URL: ")

    # Create directory for storing fetched images
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        # Fetch the image from the internet
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        # Full path for saving
        filepath = os.path.join(directory, filename)

        # Save image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Error: Invalid URL format. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Error: Unable to connect. Please check your internet connection.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()
