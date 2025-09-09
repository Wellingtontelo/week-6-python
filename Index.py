import os
import requests
from urllib.parse import urlparse
import uuid

def download_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()

    # Create directory for fetched images
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        # Fetch image using requests
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an error for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate a unique filename if missing
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Build full path for saving
        filepath = os.path.join(directory, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"Image successfully downloaded and saved as {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    download_image()