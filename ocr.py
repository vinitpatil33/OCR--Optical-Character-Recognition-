"""Extract text from an image with local Tesseract."""

import argparse
from pathlib import Path

import pytesseract
from PIL import Image, ImageOps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--lang", default="eng", help="Installed Tesseract language code")
    args = parser.parse_args()
    try:
        with Image.open(args.image) as image:
            page = ImageOps.exif_transpose(image)
            text = pytesseract.image_to_string(page, lang=args.lang, timeout=60)
    except (OSError, RuntimeError, Image.DecompressionBombError) as error:
        parser.error(str(error))
    if not text.strip():
        parser.error("No text detected. Try a sharper, higher contrast image.")
    print(text.strip())


if __name__ == "__main__":
    main()
