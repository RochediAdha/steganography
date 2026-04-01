# LSB Steganography
from PIL import Image

# Load the image input by user
def load_image(image_path):
    try:
        image = Image.open(image_path)
        return image
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

# Load the message input by user
def load_message(message_path):
    try:
        with open(message_path, 'r') as file:
            message = file.read()
        return message
    except Exception as e:
        print(f"Error loading message: {e}")
        return None

# Encode the message into the image using LSB steganography
def encode_message(image, message):
    # Convert the message to binary
    binary_message = ''.join(format(ord(char), '08b') for char in message)
    binary_message += '1111111111111110'  # End of message marker

    # Get the pixel data from the image
    pixels = image.load()
    width, height = image.size

    # Encode the message into the pixel data
    message_index = 0
    for y in range(height):
        for x in range(width):
            if message_index < len(binary_message):
                r, g, b = pixels[x, y]
                r = (r & ~1) | int(binary_message[message_index])  # Modify the least significant bit of red channel
                pixels[x, y] = (r, g, b)
                message_index += 1
            else:
                break
        if message_index >= len(binary_message):
            break

    return image

# Save the modified image
def save_image(image, output_path):
    try:
        image.save(output_path)
        print(f"Image saved successfully at {output_path}")
    except Exception as e:
        print(f"Error saving image: {e}")

# Main function to run the LSB steganography
def main():
    image_path = input("Enter the path to the image: ")
    message_path = input("Enter the path to the message file: ")
    output_path = input("Enter the path to save the modified image: ")

    image = load_image(image_path)
    if image is None:
        return

    message = load_message(message_path)
    if message is None:
        return

    modified_image = encode_message(image, message)
    save_image(modified_image, output_path)

if __name__ == "__main__": main()

