import math

def run_test():
    print("\n[3] SECURITY ANALYSIS (Violent Attack)")
    img_size = 256
    frag_size = 5
    Fm = (img_size // frag_size) ** 2
    Cn = 1120
    
    log10_U = sum(math.log10(i) for i in range(Fm - Cn + 1, Fm + 1))
    
    print(f"Total Image Fragments (Fm) : {Fm}")
    print(f"Secret Bits (Cn)           : {Cn}")
    print(f"Possible Attack Combos (U) : 10^{log10_U:.0f} combinations")

if __name__ == "__main__":
    run_test()