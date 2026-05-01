# Pixel Cipher

A Python-based steganography tool that allows users to hide and retrieve secret text messages within image files. By using Least Significant Bit (LSB) encoding, the application modifies the pixel data just enough to store information without changing the visual appearance of the image.

This project demonstrates proficiency in binary data manipulation, image processing with the Pillow library, and Python generators for efficient data streaming.

## Features

- **LSB Encoding:** Hides messages by altering the last bit of each color channel (RGB), ensuring the hidden data is invisible to the naked eye.

- **Header Verification:** Automatically adds a unique "ENCODED" key and a 32-bit length header to every encoded image to ensure data integrity during decoding.

- **Binary Stream Processing:** Utilizes Python Generators (`yield`) to process pixel data efficiently without loading the entire bitstream into memory.

- **Safety Checks:** Includes capacity calculation to prevent encoding messages that are too large for the provided image's resolution.

## Tech Stack

- **Language:** Python 3.10+

- **Libraries:** `Pillow` (`PIL`) for image manipulation.

- **Techniques:** Steganography, Binary Arithmetic, Bitwise Operations.

## Installation

This project requires the Pillow library. It is recommended to use a virtual environment.

**Clone the repository:**

```Bash
git clone https://github.com/NadiaFathi/pixel-cipher.git
```

**Install dependencies:**

```Bash
pip install Pillow
```

## Project Structure

The project is organized as a modular package to keep the encoding and decoding logic separate from the main interface:

```text
pixel_cipher/
├── pixel_cipher_modules/  # Logic package
│   ├── __init__.py        # Makes the directory a Python package
│   ├── encoder.py         # Bitwise encoding and image saving
│   └── decoder.py         # Bitstream generation and message retrieval
├── assets/                # Sample images for testing
├── main.py                # CLI interface for user interaction
└── README.md              # Project documentation
```

## Usage

Run the program and follow the prompts to either hide a message in an image or extract a hidden message from an existing one.

```Bash
python main.py
```

**Example Workflow:**

- **Encode:** Provide a source image (input.png), a secret message, and a target name (output.png).

- **Decode:** Provide the path to an encoded image to reveal the hidden text.

## Future Improvements

- [ ] **Encryption Integration:** Incorporate the `cryptography` library to encrypt messages before hiding them in pixels for double-layer security.

- [ ] **Support for Multiple Formats:** Expand testing and support for various image formats (`JPEG`, `BMP`) and handle compression artifacts.

- [ ] **Progress Bar:** Implement a CLI progress bar (using `tqdm`) for processing high-resolution images.

- [ ] **Automated Unit Testing:** Add a suite of tests using `unittest` to validate the bit-manipulation logic, ensuring that the **encoding-decoding roundtrip** remains accurate across different data types and message lengths.
