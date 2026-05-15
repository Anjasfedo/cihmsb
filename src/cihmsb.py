import numpy as np

class CIHMSB:
    def __init__(self, fragment_size=8, msb_bits=1):
        self.fragment_size = fragment_size
        self.msb_bits = msb_bits 

    def _text_to_bin(self, text):
        binary_list = []
        for char in text:
            bin_char = format(ord(char), '07b')
            for bit in bin_char:
                binary_list.append(int(bit))
        return binary_list

    def _bin_to_text(self, binary_list):
        text = ""
        for i in range(0, len(binary_list), 7):
            chunk = binary_list[i:i+7]
            if len(chunk) < 7: break
            chunk_str = "".join(map(str, chunk))
            text += chr(int(chunk_str, 2))
        return text

    def _extract_image_msb(self, image_array):
        h, w = image_array.shape
        h_trunc = h - (h % self.fragment_size)
        w_trunc = w - (w % self.fragment_size)
        
        msb_pool = []
        for i in range(0, h_trunc, self.fragment_size):
            for j in range(0, w_trunc, self.fragment_size):
                fragment = image_array[i:i+self.fragment_size, j:j+self.fragment_size]
                avg_val = int(np.mean(fragment))
                
                bin_avg = format(avg_val, '08b')
                for b in range(self.msb_bits):
                    msb_pool.append(int(bin_avg[b]))
        return msb_pool

    def embed(self, image_array, secret_text):
        secret_bits = self._text_to_bin(secret_text)
        msb_pool = self._extract_image_msb(image_array)
        if len(secret_bits) > len(msb_pool):
            raise ValueError("Kapasitas tidak cukup.")
        return [1 if secret_bits[i] == msb_pool[i] else 0 for i in range(len(secret_bits))]

    def extract(self, image_array, mapping_flag):
        msb_pool = self._extract_image_msb(image_array)
        secret_bits = [1 if mapping_flag[i] == msb_pool[i] else 0 for i in range(len(mapping_flag))]
        return self._bin_to_text(secret_bits)