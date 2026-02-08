from PIL import Image
import os
import random

class ImageEncryptor:
    """
    A class to handle image encryption and decryption using pixel manipulation.
    """

    def __init__(self):
        pass

    def _apply_operation(self, image_path, key, output_path, operation='encrypt'):
        """
        Applies a reversible mathematical operation to the image pixels.
        
        Args:
            image_path (str): Path to the input image.
            key (int): Encryption key (0-255).
            output_path (str): Path to save the processed image.
            operation (str): 'encrypt' or 'decrypt'.
        """
        try:
            # Open the image
            with Image.open(image_path) as img:
                # Ensure image is in RGB or RGBA mode
                original_mode = img.mode
                if original_mode not in ('RGB', 'RGBA'):
                    img = img.convert('RGB')
                
                # Load pixel data
                pixels = img.load()
                width, height = img.size

                # Create a new image for output to avoid modifying the original in memory
                output_img = Image.new(img.mode, img.size)
                output_pixels = output_img.load()

                print(f"Processing image: {width}x{height} pixels...")

                # Iterate through each pixel
                for x in range(width):
                    for y in range(height):
                        pixel = pixels[x, y]
                        
                        # Apply operation to each channel (R, G, B)
                        new_pixel = []
                        for i in range(3): # R, G, B are the first 3 channels
                            val = pixel[i]
                            
                            # XOR Operation (Reversible with the same key)
                            # This is the core encryption logic
                            new_val = val ^ key
                            
                            new_pixel.append(new_val)
                        
                        # Handle Alpha channel if present (preserve it)
                        if len(pixel) == 4:
                            new_pixel.append(pixel[3])
                        
                        output_pixels[x, y] = tuple(new_pixel)

                # Save the processed image
                output_img.save(output_path)
                print(f"Success! Image saved to: {output_path}")

        except Exception as e:
            print(f"Error processing image: {e}")
            raise

    def encrypt(self, image_path, key, output_path):
        """
        Encrypts an image using the provided key.
        """
        print(f"Encrypting {image_path} with key {key}...")
        self._apply_operation(image_path, key, output_path, operation='encrypt')

    def decrypt(self, image_path, key, output_path):
        """
        Decrypts an image using the provided key.
        """
        print(f"Decrypting {image_path} with key {key}...")
        self._apply_operation(image_path, key, output_path, operation='decrypt')
