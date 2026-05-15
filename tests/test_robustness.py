import numpy as np
from PIL import Image
import io
from src.cihmsb import CIHMSB

def _calculate_ber(original_bits, extracted_bits):
    error_count = sum(1 for o, e in zip(original_bits, extracted_bits) if o != e)
    return (error_count / len(original_bits)) * 100

def run_test():
    print("\n[5] ROBUSTNESS ANALYSIS: AWGN & JPEG")
    np.random.seed(42)
    cover_image = np.random.randint(0, 256, (256, 256), dtype=np.uint8)
    cihmsb = CIHMSB(fragment_size=5, msb_bits=1)
    secret_message = "A" * 160
    
    mapping_flag = cihmsb.embed(cover_image, secret_message)
    original_bits = cihmsb._text_to_bin(secret_message)
    
    print("--- AWGN (Gaussian Noise) ---")
    variances = [0.1, 0.5, 1.0]
    for var in variances:
        noise = np.random.normal(0, var * 255, cover_image.shape)
        attacked_img = np.clip(cover_image + noise, 0, 255).astype(np.uint8)
        
        extracted_text = cihmsb.extract(attacked_img, mapping_flag)
        extracted_bits = cihmsb._text_to_bin(extracted_text)
        
        min_len = min(len(original_bits), len(extracted_bits))
        ber = _calculate_ber(original_bits[:min_len], extracted_bits[:min_len])
        print(f"Variance {var:<3} -> BER: {ber:.2f}%")

    print("\n--- JPEG Compression ---")
    qualities = [90, 70, 50]
    for q in qualities:
        pil_img = Image.fromarray(cover_image)
        buffer = io.BytesIO()
        pil_img.save(buffer, format="JPEG", quality=q)
        
        buffer.seek(0)
        attacked_img = np.array(Image.open(buffer))
        
        extracted_text = cihmsb.extract(attacked_img, mapping_flag)
        extracted_bits = cihmsb._text_to_bin(extracted_text)
        
        min_len = min(len(original_bits), len(extracted_bits))
        ber = _calculate_ber(original_bits[:min_len], extracted_bits[:min_len])
        print(f"Quality {q:<4} -> BER: {ber:.2f}%")

if __name__ == "__main__":
    run_test()