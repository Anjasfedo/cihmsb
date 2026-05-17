# Coverless Steganography CIHMSB

This repository contains a Python implementation of the Coverless Information Hiding Method based on the Most Significant Bit (CIHMSB). 

Unlike traditional steganography methods like LSB that manipulate pixel values, this coverless approach uses the intrinsic features of an image to generate a mapping flag. The original image remains completely unaltered, achieving an infinite PSNR value and bypassing conventional steganalysis detection.

### Academic Attribution

The code in this repository is an independent breakdown and implementation based on the following academic paper:

"A Novel Coverless Information Hiding Method Based on the Most Significant Bit of the Cover Image" by Lina Yang, Haiyu Deng, and Xiaocui Dang (IEEE Access, 2020).
DOI: 10.1109/ACCESS.2020.3000993

### Repository Structure

- assets/: Directory for storing cover images.
- src/: Directory for the core CIHMSB module.
- tests/: Directory for unit tests.
- main.py: A quickstart example showing how to hide and reveal a message.
- README.md: Project documentation.

### Requirements

- Python 3.x
- NumPy
- Pillow (PIL)

### How to Run

1. Clone this repository.
2. Run the main script from the root directory:
   python main.py

### Running Tests

To verify the academic claims, capacity limits, and extraction logic, this repository includes a comprehensive test suite that replicates the original paper's experiments (Security Analysis, Hiding Capacity, Image Quality Assessment, and Robustness against AWGN/JPEG).

Run the master test file from the root directory:
python run_tests.py

*Developed for academic research purposes. Last updated May 2026.*
