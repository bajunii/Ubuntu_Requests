# Ubuntu Image Downloader

A Python script that embodies Ubuntu principles while providing a practical tool for downloading images from the web.

## Ubuntu Principles Implemented

- **Community**: Connects to the wider web community by fetching shared visual content
- **Respect**: Handles errors gracefully without crashing, respects server responses
- **Sharing**: Organizes fetched images in a dedicated directory for easy sharing
- **Practicality**: Creates a tool that serves the real need of downloading and organizing images

## Features

- ✅ Prompts user for image URLs
- ✅ Creates "Fetched_Images" directory automatically
- ✅ Downloads images using the requests library
- ✅ Handles HTTP errors gracefully
- ✅ Extracts appropriate filenames from URLs
- ✅ Generates fallback filenames when needed
- ✅ Saves images in binary mode
- ✅ Prevents overwriting existing files
- ✅ Validates URLs before attempting download
- ✅ Shows download progress and file information
- ✅ Supports multiple image downloads in one session

## Requirements

- Python 3.6+
- requests library

## Installation

1. Clone or download this repository
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the script:

   ```bash
   python image_downloader.py
   ```

2. Enter image URLs when prompted
3. Images will be saved to the `Fetched_Images` directory
4. Type 'quit' to exit the program

## Example

```text
🐧 Ubuntu Image Downloader
==================================================
Connecting communities through shared visual content
Built with Ubuntu principles: Community, Respect, Sharing, Practicality

📁 Images directory ready: C:\path\to\Fetched_Images

--------------------------------------------------
🔗 Enter image URL (or 'quit' to exit): https://example.com/image.jpg
📝 Using filename: image.jpg
🌐 Connecting to: https://example.com/image.jpg
✅ Successfully downloaded: image.jpg
📁 Saved to: Fetched_Images\image.jpg
📊 File size: 0.25 MB
🎉 Download completed successfully!
```

## Error Handling

The script gracefully handles various error conditions:

- Invalid URLs
- Network connection issues
- HTTP errors (404, 403, etc.)
- File permission errors
- Non-image content types (with warnings)
- Existing file conflicts

## File Naming

The script intelligently handles filenames:

1. Extracts filename from URL if available
2. Generates timestamp-based names for URLs without filenames
3. Uses Content-Type headers to determine file extensions
4. Prevents overwriting by offering rename options
5. Provides UUID-based fallback names

## Directory Structure

```text
Ubuntu_Requests/
├── image_downloader.py    # Main script
├── requirements.txt       # Dependencies
├── README.md             # This file
└── Fetched_Images/       # Auto-created directory for downloaded images
    ├── image1.jpg
    ├── photo_20250907_143022.png
    └── ...
```

## Contributing

This project embodies the Ubuntu philosophy of community collaboration. Feel free to contribute improvements while maintaining the core principles of respect, sharing, and practicality.
