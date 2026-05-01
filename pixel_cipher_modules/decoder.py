from PIL import Image

def bit_stream(img: Image.Image) -> iter:
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            yield r & 1
            yield g & 1
            yield b & 1


def read_bits(stream: iter, n: int) -> str:
    return ''.join(str(next(stream)) for _ in range(n))


def bits_to_text(bits: str) -> str:
    return ''.join(
        chr(int(bits[i:i+8], 2))
        for i in range(0, len(bits), 8)
    )


def decode(input_path: str) -> str:
    with Image.open(input_path) as img:

        stream = bit_stream(img)

        key = bits_to_text(read_bits(stream, 56))
        if key != "ENCODED":
            raise ValueError("Image isn't encoded.")

        message_length = int(read_bits(stream, 32), 2)

        message = bits_to_text(read_bits(stream, message_length))

        return message