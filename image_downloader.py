#!/usr/bin/env python3
"""
Ubuntu Image Downloader

A Python script that embodies Ubuntu principles:
- Community: Connects to the wider web community by fetching images
- Respect: Handles errors gracefully without crashing
- Sharing: Organizes fetched images for later sharing
- Practicality: Creates a tool that serves a real need

Author: Ubuntu Requests Project
Date: September 7, 2025
"""

import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path
import mimetypes
import uuid
from datetime import datetime


def create_images_directory():
    """
    Create the Fetched_Images directory if it doesn't exist.
    Follows Ubuntu principle of Sharing by organizing content.
    """
    images_dir = Path("Fetched_Images")
    images_dir.mkdir(exist_ok=True)
    return images_dir


def extract_filename_from_url(url):
    """
    Extract filename from URL or generate one if not available.
    Respects the original naming while ensuring compatibility.
    """
    try:
        # Parse the URL and get the path
        parsed_url = urlparse(url)
        path = unquote(parsed_url.path)
        
        # Extract filename from path
        filename = Path(path).name
        
        # If no filename or extension, generate one
        if not filename or '.' not in filename:
            # Try to guess extension from Content-Type header
            try:
                response = requests.head(url, timeout=10)
                content_type = response.headers.get('content-type', '')
                extension = mimetypes.guess_extension(content_type.split(';')[0])
                if not extension:
                    extension = '.jpg'  # Default to jpg
            except:
                extension = '.jpg'  # Fallback
            
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_{timestamp}{extension}"
        
        return filename
    
    except Exception:
        # Fallback to UUID-based filename
        return f"image_{uuid.uuid4().hex[:8]}.jpg"


def download_image(url, filename, images_dir):
    """
    Download image from URL and save it to the specified directory.
    Implements Ubuntu principles of Respect through graceful error handling.
    """
    try:
        print(f"🌐 Connecting to: {url}")
        
        # Send GET request with proper headers and timeout
        headers = {
            'User-Agent': 'Ubuntu-Requests-ImageDownloader/1.0'
        }
        
        response = requests.get(url, headers=headers, timeout=30, stream=True)
        
        # Check if request was successful
        response.raise_for_status()
        
        # Verify content type is an image
        content_type = response.headers.get('content-type', '').lower()
        if not content_type.startswith('image/'):
            print(f"⚠️  Warning: Content type '{content_type}' may not be an image")
        
        # Create full file path
        file_path = images_dir / filename
        
        # Download and save the image in binary mode
        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        
        # Get file size for user feedback
        file_size = file_path.stat().st_size
        file_size_mb = file_size / (1024 * 1024)
        
        print(f"✅ Successfully downloaded: {filename}")
        print(f"📁 Saved to: {file_path}")
        print(f"📊 File size: {file_size_mb:.2f} MB")
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error occurred: {e}")
        return False
    
    except FileNotFoundError:
        print(f"❌ Could not create file: {file_path}")
        return False
    
    except PermissionError:
        print(f"❌ Permission denied: Cannot write to {file_path}")
        return False
    
    except Exception as e:
        print(f"❌ Unexpected error occurred: {e}")
        return False


def validate_url(url):
    """
    Validate the provided URL format.
    """
    try:
        parsed = urlparse(url)
        return bool(parsed.scheme and parsed.netloc)
    except:
        return False


def main():
    """
    Main function that orchestrates the image downloading process.
    Embodies Ubuntu principle of Community by connecting users to web resources.
    """
    print("🐧 Ubuntu Image Downloader")
    print("=" * 50)
    print("Connecting communities through shared visual content")
    print("Built with Ubuntu principles: Community, Respect, Sharing, Practicality")
    print()
    
    # Create images directory
    try:
        images_dir = create_images_directory()
        print(f"📁 Images directory ready: {images_dir.absolute()}")
    except Exception as e:
        print(f"❌ Failed to create images directory: {e}")
        return
    
    while True:
        print("\n" + "-" * 50)
        
        # Prompt user for URL
        url = input("🔗 Enter image URL (or 'quit' to exit): ").strip()
        
        # Check for quit condition
        if url.lower() in ['quit', 'exit', 'q']:
            print("👋 Thank you for using Ubuntu Image Downloader!")
            break
        
        # Validate URL
        if not url:
            print("⚠️  Please enter a valid URL")
            continue
        
        if not validate_url(url):
            print("⚠️  Invalid URL format. Please include http:// or https://")
            continue
        
        # Extract filename
        filename = extract_filename_from_url(url)
        print(f"📝 Using filename: {filename}")
        
        # Check if file already exists
        file_path = images_dir / filename
        if file_path.exists():
            overwrite = input(f"⚠️  File '{filename}' already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite not in ['y', 'yes']:
                # Generate unique filename
                name, ext = filename.rsplit('.', 1) if '.' in filename else (filename, 'jpg')
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{name}_{timestamp}.{ext}"
                print(f"📝 Using new filename: {filename}")
        
        # Download the image
        success = download_image(url, filename, images_dir)
        
        if success:
            print("🎉 Download completed successfully!")
        else:
            print("😞 Download failed. Please try again with a different URL.")
        
        # Ask if user wants to download another image
        continue_download = input("\n🔄 Download another image? (y/n): ").strip().lower()
        if continue_download not in ['y', 'yes']:
            print("👋 Thank you for using Ubuntu Image Downloader!")
            break


if __name__ == "__main__":
    main()
