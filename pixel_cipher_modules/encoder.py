from PIL import Image

def unicode_to_bits(text: str) -> str:
    return ''.join(format(ord(c), '08b') for c in text)


def encode(input_path: str, output_path: str, message: str):

    key_bits = unicode_to_bits("ENCODED")
    message_bits = unicode_to_bits(message)
    header_bits = format(len(message_bits), '032b')

    bitstream = key_bits + header_bits + message_bits

    with Image.open(input_path) as img:

        pixels = img.load()
        width, height = img.size

        capacity = width * height * 3
        if len(bitstream) > capacity:
            raise ValueError("Message too large for image")

        i = 0

        for x in range(width):
            for y in range(height):

                if i >= len(bitstream):
                    break

                r, g, b = pixels[x, y]

                if i < len(bitstream):
                    r = (r & ~1) | int(bitstream[i])
                    i += 1

                if i < len(bitstream):
                    g = (g & ~1) | int(bitstream[i])
                    i += 1

                if i < len(bitstream):
                    b = (b & ~1) | int(bitstream[i])
                    i += 1

                pixels[x, y] = (r, g, b)

        img.save(output_path)