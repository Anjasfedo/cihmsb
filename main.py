import numpy as np
from PIL import Image
from src.cihmsb import CIHMSB

def run_example():
    img_pil = Image.open('assets/cover.png').convert('L')
    img_array = np.array(img_pil)

    cihmsb = CIHMSB(fragment_size=8, msb_bits=4)

    secret_message = "SECRET MESSAGE"
    print(f"Original Message: {secret_message}")

    mapping_flag = cihmsb.embed(img_array, secret_message)
    print(f"Transmitted Mapping Flag: {mapping_flag[:10]}... (Total {len(mapping_flag)} bits)")

    extracted_message = cihmsb.extract(img_array, mapping_flag)
    print(f"Extracted Message: {extracted_message}")

if __name__ == "__main__":
    run_example()