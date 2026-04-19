# ST7789 display driver for MicroPython
import time
from parallel_io import ParallelIO

class ST7789:
    # Full 8x8 dot matrix character set
    font_8x8 = {
        'A': [0x18, 0x24, 0x42, 0x42, 0x7E, 0x42, 0x42, 0x00],
        'B': [0x7C, 0x42, 0x42, 0x7C, 0x42, 0x42, 0x7C, 0x00],
        'C': [0x3C, 0x42, 0x40, 0x40, 0x40, 0x42, 0x3C, 0x00],
        'D': [0x78, 0x44, 0x42, 0x42, 0x42, 0x44, 0x78, 0x00],
        'E': [0x7E, 0x40, 0x40, 0x7C, 0x40, 0x40, 0x7E, 0x00],
        'F': [0x7E, 0x40, 0x40, 0x7C, 0x40, 0x40, 0x40, 0x00],
        'G': [0x3C, 0x42, 0x40, 0x4E, 0x42, 0x42, 0x3C, 0x00],
        'H': [0x42, 0x42, 0x42, 0x7E, 0x42, 0x42, 0x42, 0x00],
        'I': [0x38, 0x10, 0x10, 0x10, 0x10, 0x10, 0x38, 0x00],
        'J': [0x1C, 0x08, 0x08, 0x08, 0x48, 0x48, 0x30, 0x00],
        'K': [0x42, 0x44, 0x48, 0x70, 0x48, 0x44, 0x42, 0x00],
        'L': [0x40, 0x40, 0x40, 0x40, 0x40, 0x40, 0x7E, 0x00],
        'M': [0x42, 0x66, 0x5A, 0x42, 0x42, 0x42, 0x42, 0x00],
        'N': [0x42, 0x62, 0x52, 0x4A, 0x46, 0x42, 0x42, 0x00],
        'O': [0x3C, 0x42, 0x42, 0x42, 0x42, 0x42, 0x3C, 0x00],
        'P': [0x7C, 0x42, 0x42, 0x7C, 0x40, 0x40, 0x40, 0x00],
        'Q': [0x3C, 0x42, 0x42, 0x42, 0x4A, 0x44, 0x3A, 0x00],
        'R': [0x7C, 0x42, 0x42, 0x7C, 0x48, 0x44, 0x42, 0x00],
        'S': [0x3C, 0x42, 0x40, 0x3C, 0x02, 0x42, 0x3C, 0x00],
        'T': [0xFE, 0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x00],
        'U': [0x42, 0x42, 0x42, 0x42, 0x42, 0x42, 0x3C, 0x00],
        'V': [0x42, 0x42, 0x42, 0x42, 0x42, 0x24, 0x18, 0x00],
        'W': [0x42, 0x42, 0x42, 0x42, 0x5A, 0x66, 0x42, 0x00],
        'X': [0x42, 0x42, 0x24, 0x18, 0x24, 0x42, 0x42, 0x00],
        'Y': [0x82, 0x44, 0x28, 0x10, 0x10, 0x10, 0x10, 0x00],
        'Z': [0x7E, 0x02, 0x04, 0x08, 0x10, 0x20, 0x7E, 0x00],
        'a': [0x00, 0x00, 0x38, 0x04, 0x3C, 0x44, 0x3C, 0x00],
        'b': [0x40, 0x40, 0x78, 0x44, 0x44, 0x44, 0x78, 0x00],
        'c': [0x00, 0x00, 0x38, 0x44, 0x40, 0x44, 0x38, 0x00],
        'd': [0x04, 0x04, 0x3C, 0x44, 0x44, 0x44, 0x3C, 0x00],
        'e': [0x00, 0x00, 0x38, 0x44, 0x7C, 0x40, 0x38, 0x00],
        'f': [0x0C, 0x10, 0x10, 0x38, 0x10, 0x10, 0x10, 0x00],
        'g': [0x00, 0x00, 0x3C, 0x44, 0x44, 0x3C, 0x04, 0x38],
        'h': [0x40, 0x40, 0x78, 0x44, 0x44, 0x44, 0x44, 0x00],
        'i': [0x10, 0x00, 0x10, 0x10, 0x10, 0x10, 0x10, 0x00],
        'j': [0x04, 0x00, 0x04, 0x04, 0x04, 0x44, 0x44, 0x38],
        'k': [0x40, 0x40, 0x48, 0x50, 0x60, 0x50, 0x48, 0x00],
        'l': [0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x00],
        'm': [0x00, 0x00, 0x68, 0x54, 0x54, 0x54, 0x54, 0x00],
        'n': [0x00, 0x00, 0x58, 0x64, 0x44, 0x44, 0x44, 0x00],
        'o': [0x00, 0x00, 0x38, 0x44, 0x44, 0x44, 0x38, 0x00],
        'p': [0x00, 0x00, 0x78, 0x44, 0x44, 0x44, 0x78, 0x40],
        'q': [0x00, 0x00, 0x3C, 0x44, 0x44, 0x44, 0x3C, 0x04],
        'r': [0x00, 0x00, 0x58, 0x64, 0x40, 0x40, 0x40, 0x00],
        's': [0x00, 0x00, 0x3C, 0x40, 0x38, 0x04, 0x78, 0x00],
        't': [0x10, 0x10, 0x38, 0x10, 0x10, 0x10, 0x0C, 0x00],
        'u': [0x00, 0x00, 0x44, 0x44, 0x44, 0x44, 0x3C, 0x00],
        'v': [0x00, 0x00, 0x44, 0x44, 0x44, 0x28, 0x10, 0x00],
        'w': [0x00, 0x00, 0x44, 0x44, 0x54, 0x54, 0x28, 0x00],
        'x': [0x00, 0x00, 0x44, 0x28, 0x10, 0x28, 0x44, 0x00],
        'y': [0x00, 0x00, 0x44, 0x44, 0x44, 0x3C, 0x04, 0x38],
        'z': [0x00, 0x00, 0x7C, 0x04, 0x38, 0x40, 0x7C, 0x00],
        '0': [0x3C, 0x42, 0x46, 0x4A, 0x52, 0x62, 0x3C, 0x00],
        '1': [0x10, 0x30, 0x10, 0x10, 0x10, 0x10, 0x38, 0x00],
        '2': [0x3C, 0x42, 0x02, 0x0C, 0x30, 0x40, 0x7E, 0x00],
        '3': [0x3C, 0x42, 0x02, 0x1C, 0x02, 0x42, 0x3C, 0x00],
        '4': [0x04, 0x0C, 0x14, 0x24, 0x7E, 0x04, 0x04, 0x00],
        '5': [0x7E, 0x40, 0x7C, 0x02, 0x02, 0x42, 0x3C, 0x00],
        '6': [0x1C, 0x20, 0x40, 0x7C, 0x42, 0x42, 0x3C, 0x00],
        '7': [0x7E, 0x02, 0x04, 0x08, 0x10, 0x10, 0x10, 0x00],
        '8': [0x3C, 0x42, 0x42, 0x3C, 0x42, 0x42, 0x3C, 0x00],
        '9': [0x3C, 0x42, 0x42, 0x3E, 0x02, 0x04, 0x38, 0x00],
        ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
        '!': [0x10, 0x10, 0x10, 0x10, 0x10, 0x00, 0x10, 0x00],
        '.': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x00],
        ',': [0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x10, 0x20],
        '?': [0x38, 0x44, 0x04, 0x08, 0x10, 0x00, 0x10, 0x00],
        ';': [0x00, 0x00, 0x10, 0x00, 0x00, 0x10, 0x10, 0x20],
        ':': [0x00, 0x00, 0x10, 0x00, 0x00, 0x00, 0x10, 0x00],
        '-': [0x00, 0x00, 0x00, 0x7C, 0x00, 0x00, 0x00, 0x00],
        '_': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x7C],
        '+': [0x00, 0x10, 0x10, 0x7C, 0x10, 0x10, 0x00, 0x00],
        '=': [0x00, 0x00, 0x00, 0x7C, 0x00, 0x7C, 0x00, 0x00],
        '*': [0x00, 0x28, 0x10, 0x7C, 0x10, 0x28, 0x00, 0x00],
        '/': [0x00, 0x04, 0x08, 0x10, 0x20, 0x40, 0x00, 0x00],
        '\\': [0x00, 0x40, 0x20, 0x10, 0x08, 0x04, 0x00, 0x00],
        '|': [0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x00],
        '(': [0x08, 0x10, 0x20, 0x20, 0x20, 0x10, 0x08, 0x00],
        ')': [0x20, 0x10, 0x08, 0x08, 0x08, 0x10, 0x20, 0x00],
        '[': [0x38, 0x20, 0x20, 0x20, 0x20, 0x20, 0x38, 0x00],
        ']': [0x38, 0x08, 0x08, 0x08, 0x08, 0x08, 0x38, 0x00],
        '{': [0x0C, 0x10, 0x10, 0x20, 0x10, 0x10, 0x0C, 0x00],
        '}': [0x30, 0x08, 0x08, 0x04, 0x08, 0x08, 0x30, 0x00],
        '<': [0x04, 0x08, 0x10, 0x20, 0x10, 0x08, 0x04, 0x00],
        '>': [0x20, 0x10, 0x08, 0x04, 0x08, 0x10, 0x20, 0x00],
        '@': [0x3C, 0x42, 0x5A, 0x5A, 0x5C, 0x40, 0x3C, 0x00],
        '#': [0x24, 0x24, 0x7E, 0x24, 0x7E, 0x24, 0x24, 0x00],
        '$': [0x10, 0x3C, 0x50, 0x38, 0x14, 0x78, 0x10, 0x00],
        '%': [0x62, 0x64, 0x08, 0x10, 0x26, 0x46, 0x00, 0x00],
        '&': [0x30, 0x48, 0x48, 0x30, 0x4A, 0x44, 0x3A, 0x00],
        '^': [0x10, 0x28, 0x44, 0x00, 0x00, 0x00, 0x00, 0x00],
        '"': [0x28, 0x28, 0x28, 0x00, 0x00, 0x00, 0x00, 0x00],
        "'": [0x10, 0x10, 0x10, 0x00, 0x00, 0x00, 0x00, 0x00],
        '`': [0x20, 0x10, 0x08, 0x00, 0x00, 0x00, 0x00, 0x00],
        '~': [0x00, 0x00, 0x34, 0x58, 0x00, 0x00, 0x00, 0x00],
    }

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.parallel = ParallelIO()
        self.reset()
        self.init()
    
    def reset(self):
        """Reset the display"""
        self.parallel.reset.value(0)
        time.sleep_ms(100)
        self.parallel.reset.value(1)
        time.sleep_ms(100)
    
    def init(self):
        """Initialize the ST7789 display"""
        commands = [
            (0x01, None),  # Software reset
            (0x11, None),  # Exit sleep mode
            (0x36, 0x00),  # Memory access control - Adjust display orientation
            (0x3A, 0x55),  # Pixel format: 16 bits
            (0xB2, [0x0C, 0x0C, 0x00, 0x33, 0x33]),
            (0xB7, 0x35),
            (0xBB, 0x19),
            (0xC0, 0x3C),  # Increase brightness
            (0xC2, 0x01),
            (0xC3, 0x22),  # Increase brightness
            (0xC4, 0x30),  # Increase brightness
            (0xC6, 0x0F),
            (0xD0, [0xA4, 0xA1]),
            (0xE0, [0xD0, 0x04, 0x0D, 0x11, 0x13, 0x2B, 0x3F, 0x54, 0x4C, 0x18, 0x0D, 0x0B, 0x1F, 0x23]),
            (0xE1, [0xD0, 0x04, 0x0C, 0x11, 0x13, 0x2C, 0x3F, 0x44, 0x51, 0x2F, 0x1F, 0x1F, 0x20, 0x23]),
            (0x29, None),  # Display on
        ]
        
        # Send command sequence
        for cmd, data in commands:
            self.parallel.write_cmd(cmd)
            if data is not None:
                if isinstance(data, list):
                    for d in data:
                        self.parallel.write_data(d)
                else:
                    self.parallel.write_data(data)
            time.sleep_ms(10)
    
    def fill_screen(self, color):
        """Quickly fill the entire screen with the specified color"""
        parallel = self.parallel
        cs = parallel.cs
        dc = parallel.dc
        wr = parallel.wr
        data_pins = parallel.data_pins
        
        # Pre-calculate color bit values
        color_high = (color >> 8) & 0xFF
        color_low = color & 0xFF
        
        cs(1)
        dc(0)
        cs(0)
        
        # Set command 0x2B (row address set)
        d0, d1, d2, d3, d4, d5, d6, d7 = data_pins
        d0((0x2B >> 0) & 0x01); d1((0x2B >> 1) & 0x01); d2((0x2B >> 2) & 0x01); d3((0x2B >> 3) & 0x01)
        d4((0x2B >> 4) & 0x01); d5((0x2B >> 5) & 0x01); d6((0x2B >> 6) & 0x01); d7((0x2B >> 7) & 0x01)
        wr(0); wr(1)
        
        # Start row address 0x0000
        dc(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        
        # End row address 0x013F (319)
        d0((0x01 >> 0) & 0x01); d1((0x01 >> 1) & 0x01); d2((0x01 >> 2) & 0x01); d3((0x01 >> 3) & 0x01)
        d4((0x01 >> 4) & 0x01); d5((0x01 >> 5) & 0x01); d6((0x01 >> 6) & 0x01); d7((0x01 >> 7) & 0x01)
        wr(0); wr(1)
        d0((0x3F >> 0) & 0x01); d1((0x3F >> 1) & 0x01); d2((0x3F >> 2) & 0x01); d3((0x3F >> 3) & 0x01)
        d4((0x3F >> 4) & 0x01); d5((0x3F >> 5) & 0x01); d6((0x3F >> 6) & 0x01); d7((0x3F >> 7) & 0x01)
        wr(0); wr(1)
        
        # Column address set (0x2A)
        dc(0)
        d0((0x2A >> 0) & 0x01); d1((0x2A >> 1) & 0x01); d2((0x2A >> 2) & 0x01); d3((0x2A >> 3) & 0x01)
        d4((0x2A >> 4) & 0x01); d5((0x2A >> 5) & 0x01); d6((0x2A >> 6) & 0x01); d7((0x2A >> 7) & 0x01)
        wr(0); wr(1)
        
        # Start column address 0x0023 (35)
        dc(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0((0x23 >> 0) & 0x01); d1((0x23 >> 1) & 0x01); d2((0x23 >> 2) & 0x01); d3((0x23 >> 3) & 0x01)
        d4((0x23 >> 4) & 0x01); d5((0x23 >> 5) & 0x01); d6((0x23 >> 6) & 0x01); d7((0x23 >> 7) & 0x01)
        wr(0); wr(1)
        
        # End column address 0x00E6 (230)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0((0xE6 >> 0) & 0x01); d1((0xE6 >> 1) & 0x01); d2((0xE6 >> 2) & 0x01); d3((0xE6 >> 3) & 0x01)
        d4((0xE6 >> 4) & 0x01); d5((0xE6 >> 5) & 0x01); d6((0xE6 >> 6) & 0x01); d7((0xE6 >> 7) & 0x01)
        wr(0); wr(1)
        
        # Memory write command (0x2C)
        dc(0)
        d0((0x2C >> 0) & 0x01); d1((0x2C >> 1) & 0x01); d2((0x2C >> 2) & 0x01); d3((0x2C >> 3) & 0x01)
        d4((0x2C >> 4) & 0x01); d5((0x2C >> 5) & 0x01); d6((0x2C >> 6) & 0x01); d7((0x2C >> 7) & 0x01)
        wr(0); wr(1)
        dc(1)
        
        # Pre-calculate color bits
        h0 = (color_high >> 0) & 0x01; h1 = (color_high >> 1) & 0x01; h2 = (color_high >> 2) & 0x01; h3 = (color_high >> 3) & 0x01
        h4 = (color_high >> 4) & 0x01; h5 = (color_high >> 5) & 0x01; h6 = (color_high >> 6) & 0x01; h7 = (color_high >> 7) & 0x01
        l0 = (color_low >> 0) & 0x01; l1 = (color_low >> 1) & 0x01; l2 = (color_low >> 2) & 0x01; l3 = (color_low >> 3) & 0x01
        l4 = (color_low >> 4) & 0x01; l5 = (color_low >> 5) & 0x01; l6 = (color_low >> 6) & 0x01; l7 = (color_low >> 7) & 0x01
        
        # Calculate total number of pixels
        width = self.width
        height = self.height
        
        # Use unrolled loop to reduce Python loop overhead
        total_pixels = width * height
        remaining = total_pixels
        
        # Fast fill - Unrolled loop version
        while remaining >= 8:
            # Pixel 1
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 2
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 3
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 4
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 5
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 6
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 7
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            # Pixel 8
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            remaining -= 8
        
        # Handle remaining pixels
        while remaining > 0:
            d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
            d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
            remaining -= 1
        
        cs(1)
    
    def fill_rainbow(self):
        """Quickly fill the entire screen with a rainbow gradient"""
        parallel = self.parallel
        cs = parallel.cs
        dc = parallel.dc
        wr = parallel.wr
        data_pins = parallel.data_pins
        
        cs(1)
        dc(0)
        cs(0)
        
        # Set command 0x2B (row address set)
        d0, d1, d2, d3, d4, d5, d6, d7 = data_pins
        d0((0x2B >> 0) & 0x01); d1((0x2B >> 1) & 0x01); d2((0x2B >> 2) & 0x01); d3((0x2B >> 3) & 0x01)
        d4((0x2B >> 4) & 0x01); d5((0x2B >> 5) & 0x01); d6((0x2B >> 6) & 0x01); d7((0x2B >> 7) & 0x01)
        wr(0); wr(1)
        
        # Start row address 0x0000
        dc(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        
        # End row address 0x013F (319)
        d0((0x01 >> 0) & 0x01); d1((0x01 >> 1) & 0x01); d2((0x01 >> 2) & 0x01); d3((0x01 >> 3) & 0x01)
        d4((0x01 >> 4) & 0x01); d5((0x01 >> 5) & 0x01); d6((0x01 >> 6) & 0x01); d7((0x01 >> 7) & 0x01)
        wr(0); wr(1)
        d0((0x3F >> 0) & 0x01); d1((0x3F >> 1) & 0x01); d2((0x3F >> 2) & 0x01); d3((0x3F >> 3) & 0x01)
        d4((0x3F >> 4) & 0x01); d5((0x3F >> 5) & 0x01); d6((0x3F >> 6) & 0x01); d7((0x3F >> 7) & 0x01)
        wr(0); wr(1)
        
        # Column address set (0x2A)
        dc(0)
        d0((0x2A >> 0) & 0x01); d1((0x2A >> 1) & 0x01); d2((0x2A >> 2) & 0x01); d3((0x2A >> 3) & 0x01)
        d4((0x2A >> 4) & 0x01); d5((0x2A >> 5) & 0x01); d6((0x2A >> 6) & 0x01); d7((0x2A >> 7) & 0x01)
        wr(0); wr(1)
        
        # Start column address 0x0023 (35)
        dc(1)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0((0x23 >> 0) & 0x01); d1((0x23 >> 1) & 0x01); d2((0x23 >> 2) & 0x01); d3((0x23 >> 3) & 0x01)
        d4((0x23 >> 4) & 0x01); d5((0x23 >> 5) & 0x01); d6((0x23 >> 6) & 0x01); d7((0x23 >> 7) & 0x01)
        wr(0); wr(1)
        
        # End column address 0x00E6 (230)
        d0(0); d1(0); d2(0); d3(0); d4(0); d5(0); d6(0); d7(0)
        wr(0); wr(1)
        d0((0xE6 >> 0) & 0x01); d1((0xE6 >> 1) & 0x01); d2((0xE6 >> 2) & 0x01); d3((0xE6 >> 3) & 0x01)
        d4((0xE6 >> 4) & 0x01); d5((0xE6 >> 5) & 0x01); d6((0xE6 >> 6) & 0x01); d7((0xE6 >> 7) & 0x01)
        wr(0); wr(1)
        
        # Memory write command (0x2C)
        dc(0)
        d0((0x2C >> 0) & 0x01); d1((0x2C >> 1) & 0x01); d2((0x2C >> 2) & 0x01); d3((0x2C >> 3) & 0x01)
        d4((0x2C >> 4) & 0x01); d5((0x2C >> 5) & 0x01); d6((0x2C >> 6) & 0x01); d7((0x2C >> 7) & 0x01)
        wr(0); wr(1)
        dc(1)
        
        # Calculate total number of pixels
        width = self.width
        height = self.height
        total_pixels = width * height
        
        # Generate rainbow colors for each row
        for y in range(height):
            # Calculate color based on y position (rainbow gradient)
            hue = (y * 360) // height
            if hue < 60:
                # Red to yellow
                r = 0xFF
                g = (hue * 0xFF) // 60
                b = 0x00
            elif hue < 120:
                # Yellow to green
                r = 0xFF - ((hue - 60) * 0xFF) // 60
                g = 0xFF
                b = 0x00
            elif hue < 180:
                # Green to cyan
                r = 0x00
                g = 0xFF
                b = ((hue - 120) * 0xFF) // 60
            elif hue < 240:
                # Cyan to blue
                r = 0x00
                g = 0xFF - ((hue - 180) * 0xFF) // 60
                b = 0xFF
            elif hue < 300:
                # Blue to magenta
                r = ((hue - 240) * 0xFF) // 60
                g = 0x00
                b = 0xFF
            else:
                # Magenta to red
                r = 0xFF
                g = 0x00
                b = 0xFF - ((hue - 300) * 0xFF) // 60
            
            # Convert RGB to RGB565
            r5 = (r >> 3) & 0x1F
            g6 = (g >> 2) & 0x3F
            b5 = (b >> 3) & 0x1F
            color = (r5 << 11) | (g6 << 5) | b5
            
            # Pre-calculate color bits for this row
            color_high = (color >> 8) & 0xFF
            color_low = color & 0xFF
            h0 = (color_high >> 0) & 0x01; h1 = (color_high >> 1) & 0x01; h2 = (color_high >> 2) & 0x01; h3 = (color_high >> 3) & 0x01
            h4 = (color_high >> 4) & 0x01; h5 = (color_high >> 5) & 0x01; h6 = (color_high >> 6) & 0x01; h7 = (color_high >> 7) & 0x01
            l0 = (color_low >> 0) & 0x01; l1 = (color_low >> 1) & 0x01; l2 = (color_low >> 2) & 0x01; l3 = (color_low >> 3) & 0x01
            l4 = (color_low >> 4) & 0x01; l5 = (color_low >> 5) & 0x01; l6 = (color_low >> 6) & 0x01; l7 = (color_low >> 7) & 0x01
            
            # Draw this row with the current color
            remaining_pixels = width
            
            # Fast row fill - Unrolled loop version
            while remaining_pixels >= 8:
                # Pixel 1
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 2
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 3
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 4
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 5
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 6
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 7
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                # Pixel 8
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                remaining_pixels -= 8
            
            # Handle remaining pixels in row
            while remaining_pixels > 0:
                d0(h0); d1(h1); d2(h2); d3(h3); d4(h4); d5(h5); d6(h6); d7(h7); wr(0); wr(1)
                d0(l0); d1(l1); d2(l2); d3(l3); d4(l4); d5(l5); d6(l6); d7(l7); wr(0); wr(1)
                remaining_pixels -= 1
        
        cs(1) 
    
    def draw_pixel(self, x, y, color):
        """Draw a pixel at the specified position"""
        self.set_window(x, y, x, y)
        self.parallel.write_cmd(0x2C)
        self.parallel.write_data(color >> 8)
        self.parallel.write_data(color & 0xFF)
    
    def set_window(self, x0, y0, x1, y1):
        """Set the display window"""
        self.parallel.write_cmd(0x2A)  # Column address set
        self.parallel.write_data(x0 >> 8)
        self.parallel.write_data(x0 & 0xFF)
        self.parallel.write_data(x1 >> 8)
        self.parallel.write_data(x1 & 0xFF)
        
        self.parallel.write_cmd(0x2B)  # Row address set
        self.parallel.write_data(y0 >> 8)
        self.parallel.write_data(y0 & 0xFF)
        self.parallel.write_data(y1 >> 8)
        self.parallel.write_data(y1 & 0xFF)
    
    def draw_char(self, x, y, ch, color, bg_color, font_size=2):
        """Draw a character at the specified position"""
        # Get character bitmap data; if not available, use space
        char_data = self.font_8x8.get(ch, self.font_8x8.get(ch.upper(), [0x00] * 8))
        
        # Draw character
        for row in range(8):
            row_data = char_data[row]
            for col in range(8):
                pixel_color = color if (row_data >> (7 - col)) & 1 else bg_color
                for dy in range(font_size):
                    for dx in range(font_size):
                        self.draw_pixel(x + col * font_size + dx, y + row * font_size + dy, pixel_color)
    
    def draw_text(self, x, y, text, color, bg_color, font_size=2, spacing=2):
        """Draw text at the specified position"""
        x_pos = x
        for char in text:
            self.draw_char(x_pos, y, char, color, bg_color, font_size)
            x_pos += 8 * font_size + spacing

    def draw_rotated_text(self, x, y, text, color, bg_color, font_size=2, spacing=2):
        """Draw text rotated 90 degrees left at the specified position"""
        y_pos = y
        for char in text:
            # Draw rotated character
            self.draw_rotated_char(x, y_pos, char, color, bg_color, font_size)
            y_pos += 8 * font_size + spacing

    def draw_rotated_char(self, x, y, ch, color, bg_color, font_size=2):
        """Draw a character rotated 90 degrees left at the specified position"""
        # Get character bitmap data; if not available, use space
        char_data = self.font_8x8.get(ch, self.font_8x8.get(ch.upper(), [0x00] * 8))
        
        # Calculate character dimensions
        char_width = 8 * font_size
        char_height = 8 * font_size
        
        # Draw background rectangle first for efficiency
        self.fill_rect(x, y, char_width, char_height, bg_color)
        
        # If color is the same as background, no need to draw foreground
        if color == bg_color:
            return
        
        # Use parallel interface directly for faster drawing
        parallel = self.parallel
        cs = parallel.cs
        dc = parallel.dc
        wr = parallel.wr
        data_pins = parallel.data_pins
        
        # Pre-calculate color bytes
        color_high = (color >> 8) & 0xFF
        color_low = color & 0xFF
        
        # For each pixel in the character bitmap
        for row in range(8):
            row_data = char_data[row]
            for col in range(8):
                if (row_data >> (7 - col)) & 1:
                    # Calculate rotated coordinates
                    pixel_x = x + (7 - row) * font_size
                    pixel_y = y + col * font_size
                    
                    # Set window for this block
                    self.set_window(pixel_x, pixel_y, pixel_x + font_size - 1, pixel_y + font_size - 1)
                    
                    # Send memory write command
                    dc(0)
                    cs(0)
                    parallel.write_data8(0x2C)
                    wr(0); wr(1)
                    cs(1)
                    
                    # Send pixel data in bulk
                    dc(1)
                    cs(0)
                    
                    # Pre-calculate color bits
                    h0 = (color_high >> 0) & 0x01; h1 = (color_high >> 1) & 0x01
                    h2 = (color_high >> 2) & 0x01; h3 = (color_high >> 3) & 0x01
                    h4 = (color_high >> 4) & 0x01; h5 = (color_high >> 5) & 0x01
                    h6 = (color_high >> 6) & 0x01; h7 = (color_high >> 7) & 0x01
                    l0 = (color_low >> 0) & 0x01; l1 = (color_low >> 1) & 0x01
                    l2 = (color_low >> 2) & 0x01; l3 = (color_low >> 3) & 0x01
                    l4 = (color_low >> 4) & 0x01; l5 = (color_low >> 5) & 0x01
                    l6 = (color_low >> 6) & 0x01; l7 = (color_low >> 7) & 0x01
                    
                    # Draw font_size x font_size block
                    total_pixels = font_size * font_size
                    remaining = total_pixels
                    
                    # Unrolled loop for speed
                    while remaining >= 8:
                        # Pixel 1
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 2
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 3
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 4
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 5
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 6
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 7
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        # Pixel 8
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        remaining -= 8
                    
                    # Handle remaining pixels
                    while remaining > 0:
                        data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
                        data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7)
                        wr(0); wr(1)
                        data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
                        data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7)
                        wr(0); wr(1)
                        remaining -= 1
                    
                    cs(1)
    
#         # Draw rotated character (90 degrees left) - only draw foreground pixels, no background
#         for row in range(8):
#             row_data = char_data[row]
#             for col in range(8):
#                 if (row_data >> (7 - col)) & 1:  # Only draw foreground pixels
#                     # Rotate 90 degrees left: x and y coordinates are swapped and y is reversed
#                     for dy in range(font_size):
#                         for dx in range(font_size):
#                             self.draw_pixel(x + (7 - row) * font_size + dx, y + col * font_size + dy, color)
#                             
    def draw_rect(self, x, y, width, height, color):
        """Draw a rectangle"""
        for i in range(width):
            self.draw_pixel(x + i, y, color)
            self.draw_pixel(x + i, y + height - 1, color)
        for i in range(height):
            self.draw_pixel(x, y + i, color)
            self.draw_pixel(x + width - 1, y + i, color)
    
    def fill_rect(self, x, y, width, height, color):
        """Fill a rectangle"""
        if width <= 0 or height <= 0:
            return
            
        parallel = self.parallel
        cs = parallel.cs
        dc = parallel.dc
        wr = parallel.wr
        data_pins = parallel.data_pins
        
        # Pre-calculate color bit values
        color_high = (color >> 8) & 0xFF
        color_low = color & 0xFF
        
        # Set window for the rectangle
        self.set_window(x, y, x + width - 1, y + height - 1)
        
        # Send memory write command
        dc(0)
        cs(0)
        parallel.write_data8(0x2C)
        wr(0); wr(1)
        cs(1)
        
        # Send pixel data in bulk
        dc(1)
        cs(0)
        
        # Pre-calculate color bits
        h0 = (color_high >> 0) & 0x01; h1 = (color_high >> 1) & 0x01; h2 = (color_high >> 2) & 0x01; h3 = (color_high >> 3) & 0x01
        h4 = (color_high >> 4) & 0x01; h5 = (color_high >> 5) & 0x01; h6 = (color_high >> 6) & 0x01; h7 = (color_high >> 7) & 0x01
        l0 = (color_low >> 0) & 0x01; l1 = (color_low >> 1) & 0x01; l2 = (color_low >> 2) & 0x01; l3 = (color_low >> 3) & 0x01
        l4 = (color_low >> 4) & 0x01; l5 = (color_low >> 5) & 0x01; l6 = (color_low >> 6) & 0x01; l7 = (color_low >> 7) & 0x01
        
        # Calculate total number of pixels
        total_pixels = width * height
        remaining = total_pixels
        
        # Use unrolled loop to reduce Python loop overhead
        while remaining >= 8:
            # Pixel 1
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 2
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 3
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 4
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 5
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 6
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 7
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            # Pixel 8
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            remaining -= 8
        
        # Handle remaining pixels
        while remaining > 0:
            data_pins[0](h0); data_pins[1](h1); data_pins[2](h2); data_pins[3](h3)
            data_pins[4](h4); data_pins[5](h5); data_pins[6](h6); data_pins[7](h7); wr(0); wr(1)
            data_pins[0](l0); data_pins[1](l1); data_pins[2](l2); data_pins[3](l3)
            data_pins[4](l4); data_pins[5](l5); data_pins[6](l6); data_pins[7](l7); wr(0); wr(1)
            remaining -= 1
        
        cs(1)
    
    def display_bin_image_smart(self, filename, x, y):
        """Smart display of image, automatically detect format"""
        import os
        
        try:
            # Get file information
            stat = os.stat(filename)
            file_size = stat[6]
            
            # Open file
            with open(filename, 'rb') as f:
                # Read sample data to analyze format
                sample_data = f.read(12)  # Read 12 bytes for analysis
                f.seek(0)  # Go back to the start of the file
                
                # Analyze possible format
                format_guess = self._analyze_format(sample_data, file_size)
                
                # Display based on guessed format
                if format_guess["type"] == "RGB565":
                    self._display_rgb565(f, file_size, x, y, format_guess["width"], format_guess["height"])
                elif format_guess["type"] == "RGB888":
                    self._display_rgb888(f, file_size, x, y, format_guess["width"], format_guess["height"])
                else:
                    self._display_rgb565(f, file_size, x, y, format_guess["width"], format_guess["height"])
                    
        except Exception as e:
            pass  # Could handle error here if desired

    def _analyze_format(self, sample_data, file_size):
        """Analyze image format"""
        if len(sample_data) < 6:
            return {"type": "unknown", "width": 200, "height": 320}
        
        # Common RGB565 pattern analysis
        rgb565_count = 0
        for i in range(0, len(sample_data)-1, 2):
            high, low = sample_data[i], sample_data[i+1]
            r = high >> 3
            g = ((high & 0x07) << 3) | (low >> 5)
            b = low & 0x1F
            
            if r <= 31 and g <= 63 and b <= 31:
                rgb565_count += 1
        
        # Common RGB888 pattern
        rgb888_count = 0
        for i in range(0, len(sample_data)-2, 3):
            r, g, b = sample_data[i], sample_data[i+1], sample_data[i+2]
            if r <= 255 and g <= 255 and b <= 255:
                rgb888_count += 1
        
        # Determine the format
        if rgb565_count >= 2:
            total_pixels = file_size // 2
            possible_sizes = [
                (320, 170),
                (272, 200),
                (240, 226),
                (200, 272),
            ]
            
            for w, h in possible_sizes:
                if w * h == total_pixels:
                    return {"type": "RGB565", "width": w, "height": h}
            
            return {"type": "RGB565", "width": 400, "height": 136}
        
        elif rgb888_count >= 2:
            total_pixels = file_size // 3
            width = 200
            height = total_pixels // width
            return {"type": "RGB888", "width": width, "height": height}
        
        else:
            return {"type": "RGB565", "width": 400, "height": 136}

    def _display_rgb565(self, file_obj, file_size, x, y, width, height):
        """Display RGB565 format image, rotate counter-clockwise 90 degrees"""
        # Rotate counter-clockwise 90 degrees, swap width and height
        rotated_width = height
        rotated_height = width
        
        # Calculate actual area to display
        display_width = min(rotated_width, self.width)
        display_height = min(rotated_height, self.height)
        
        # Center display
        x = 35
        y = max(0, (self.height - display_height) // 2)
        
        # Set display window
        self.set_window(x, y, x + display_width - 1, y + display_height - 1)
        
        # Send memory write command
        self.parallel.write_cmd(0x2C)
        
        # Fast transfer
        self.parallel.dc.value(1)
        self.parallel.cs.value(0)
        
        # Pre-store pin reference
        d0, d1, d2, d3, d4, d5, d6, d7 = self.parallel.data_pins
        wr = self.parallel.wr
        
        # Read all data into memory
        file_obj.seek(0)
        all_data = file_obj.read(width * height * 2)
        
        # Send data in rotated order
        for row in range(display_height):
            for col in range(display_width):
                original_x = width - 1 - row
                original_y = col
                
                offset = (original_y * width + original_x) * 2
                
                if offset + 1 < len(all_data):
                    byte_low = all_data[offset]
                    byte_high = all_data[offset + 1]
                    
                    # Send high byte
                    d0((byte_high >> 0) & 0x01); d1((byte_high >> 1) & 0x01)
                    d2((byte_high >> 2) & 0x01); d3((byte_high >> 3) & 0x01)
                    d4((byte_high >> 4) & 0x01); d5((byte_high >> 5) & 0x01)
                    d6((byte_high >> 6) & 0x01); d7((byte_high >> 7) & 0x01)
                    wr(0); wr(1)
                    
                    # Send low byte
                    d0((byte_low >> 0) & 0x01); d1((byte_low >> 1) & 0x01)
                    d2((byte_low >> 2) & 0x01); d3((byte_low >> 3) & 0x01)
                    d4((byte_low >> 4) & 0x01); d5((byte_low >> 5) & 0x01)
                    d6((byte_low >> 6) & 0x01); d7((byte_low >> 7) & 0x01)
                    wr(0); wr(1)
        
        self.parallel.cs.value(1)

    def _display_rgb888(self, file_obj, file_size, x, y, width, height):
        """Display RGB888 format image, rotate counter-clockwise 90 degrees"""
        # Rotate counter-clockwise 90 degrees, swap width and height
        rotated_width = height
        rotated_height = width
        
        # Calculate actual area to display
        display_width = min(rotated_width, self.width)
        display_height = min(rotated_height, self.height)
        
        # Center display
        x = max(0, (self.width - display_width) // 2)
        y = max(0, (self.height - display_height) // 2)
        
        # Set display window
        self.set_window(x, y, x + display_width - 1, y + display_height - 1)
        
        # Send memory write command
        self.parallel.write_cmd(0x2C)
        
        # Fast transfer
        self.parallel.dc.value(1)
        self.parallel.cs.value(0)
        
        # Pre-store pin reference
        d0, d1, d2, d3, d4, d5, d6, d7 = self.parallel.data_pins
        wr = self.parallel.wr
        
        # Read all data into memory
        file_obj.seek(0)
        all_data = file_obj.read(width * height * 3)
        
        # Send data in rotated order
        for row in range(display_height):
            for col in range(display_width):
                original_x = width - 1 - row
                original_y = col
                
                offset = (original_y * width + original_x) * 3
                
                if offset + 2 < len(all_data):
                    r = all_data[offset]
                    g = all_data[offset + 1]
                    b = all_data[offset + 2]
                    
                    # Convert to RGB565
                    r_5bit = r >> 3
                    g_6bit = g >> 2
                    b_5bit = b >> 3
                    
                    # Construct RGB565 color value
                    rgb565 = (r_5bit << 11) | (g_6bit << 5) | b_5bit
                    
                    # Send high byte and low byte
                    byte_high = (rgb565 >> 8) & 0xFF
                    byte_low = rgb565 & 0xFF
                    
                    # Send high byte
                    d0((byte_high >> 0) & 0x01); d1((byte_high >> 1) & 0x01)
                    d2((byte_high >> 2) & 0x01); d3((byte_high >> 3) & 0x01)
                    d4((byte_high >> 4) & 0x01); d5((byte_high >> 5) & 0x01)
                    d6((byte_high >> 6) & 0x01); d7((byte_high >> 7) & 0x01)
                    wr(0); wr(1)
                    
                    # Send low byte
                    d0((byte_low >> 0) & 0x01); d1((byte_low >> 1) & 0x01)
                    d2((byte_low >> 2) & 0x01); d3((byte_low >> 3) & 0x01)
                    d4((byte_low >> 4) & 0x01); d5((byte_low >> 5) & 0x01)
                    d6((byte_low >> 6) & 0x01); d7((byte_low >> 7) & 0x01)
                    wr(0); wr(1)
        
        self.parallel.cs.value(1)




