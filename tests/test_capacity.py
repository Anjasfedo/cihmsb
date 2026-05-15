def run_test():
    print("\n[2] HIDING CAPACITY ANALYSIS")
    img_size = 256
    frag_size = 5
    fm = (img_size // frag_size) * (img_size // frag_size)
    
    print(f"Image Size          : {img_size}x{img_size}")
    print(f"Fragment Size       : {frag_size}x{frag_size}")
    print(f"Max Hiding Capacity : {fm} bits per carrier")

if __name__ == "__main__":
    run_test()