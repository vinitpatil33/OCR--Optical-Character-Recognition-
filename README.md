# Optical character recognition

Extract printed text from a local image using Tesseract. Images stay on your computer.

## Setup

Install the Tesseract engine and English language data. On Ubuntu run `sudo apt install tesseract-ocr tesseract-ocr-eng`. On macOS run `brew install tesseract`. Check that `tesseract --list-langs` includes `eng`.

From the repository root with Python 3.11 or 3.12, run

```sh
python -m pip install -r requirements.txt
python ocr.py scan.png > scan.txt
```

Replace `scan.png` with your image path. Omit the redirection to print the result. For another language, install its data and pass its code, for example `--lang fra` for French.

Use a straight, well-lit scan with dark text on a light background. Review the output for errors, especially with handwriting or tables.
