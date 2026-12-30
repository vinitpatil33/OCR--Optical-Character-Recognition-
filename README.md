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

## Install the command

With Tesseract installed, run the following in a virtual environment.

```sh
python -m pip install git+https://github.com/vinitpatil33/OCR--Optical-Character-Recognition-.git
vinit-ocr scan.png
```

## Docker

The image includes English language data. From this repository, run

```sh
docker build -t local-ocr .
docker run --rm --network none -v "$PWD:/input:ro" local-ocr /input/scan.png
```

Use a readable image in the mounted directory. Run `python -m unittest` to check text extraction and error handling with the local Python installation.
