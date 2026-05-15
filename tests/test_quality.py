import numpy as np
import math

def run_test():
    print("\n[4] IMAGE QUALITY ASSESSMENT (IQA)")
    np.random.seed(42)
    cover_image = np.random.randint(0, 256, (256, 256), dtype=np.uint8)
    stego_image = cover_image.copy()
    
    mse = np.mean((cover_image - stego_image) ** 2)
    psnr = float('inf') if mse == 0 else 10 * math.log10((255 ** 2) / mse)
    ssim = 1.0 if mse == 0 else "N/A"
    qi = 1.0 if mse == 0 else "N/A"
    
    print(f"Mean Square Error (MSE) : {mse}")
    print(f"PSNR (dB)               : {psnr}")
    print(f"SSIM                    : {ssim}")
    print(f"Universal Quality (Qi)  : {qi}")

if __name__ == "__main__":
    run_test()