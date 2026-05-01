from pixel_cipher_modules import decoder, encoder

if __name__ == "__main__":
    print("PIXEL CIPHER")
    while True:
        action = input("Encode (1) | Decode (2) | Exit (#): ").strip()
        match action:
            case "1":
                input_path = input("Image path: ").strip()
                message = input("Message: ").strip()
                output_path = input("Save as: ").strip()

                encoder.encode(input_path, output_path, message)

            case "2":
                input_path = input("Image path: ").strip()
                hidden_message = decoder.decode(input_path)
                print(f"Hidden message:\n{hidden_message}")

            case '#':
                print("End of program")
                break

            case _:
                input("Invalid option")