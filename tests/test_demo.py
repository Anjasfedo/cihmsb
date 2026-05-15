import numpy as np
from src.cihmsb import CIHMSB

def run_test():
    print("\n[1] EXPERIMENT DEMO")
    np.random.seed(42)
    cover_image = np.random.randint(0, 256, (256, 256), dtype=np.uint8)
    cihmsb = CIHMSB(fragment_size=5, msb_bits=1)
    secret_message = "A" * 160 

    mapping_flag = cihmsb.embed(cover_image, secret_message)
    extracted = cihmsb.extract(cover_image, mapping_flag)
    
    bit_length = len(mapping_flag)
    print(f"Secret message length : {len(secret_message)} characters")
    print(f"Binary bit length     : {bit_length} bits")
    print(f"Extraction Match      : {secret_message == extracted}")

if __name__ == "__main__":
    run_test()