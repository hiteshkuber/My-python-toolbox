from PIL import Image, ImageDraw, ImageFont
import sys
import os

def add_diagonal_watermark(input_image, output_image=None, watermark_text="For Loan Use Only"):
    if not os.path.exists(input_image):
        print(f"❌ File not found: {input_image}")
        return

    if output_image is None:
        output_image = os.path.splitext(input_image)[0] + "_watermarked.png"

    try:
        # Open the original image
        image = Image.open(input_image).convert("RGBA")
        width, height = image.size

        # Create a transparent layer for the watermark
        watermark_layer = Image.new("RGBA", image.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(watermark_layer)

        # Choose a font and size
        font_size = int(min(width, height) / 10)
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()

        # Calculate text size using textbbox
        bbox = draw.textbbox((0, 0), watermark_text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        # Position the text roughly in the center
        x = (width - text_width) / 2
        y = (height - text_height) / 2

        # Draw the watermark in white with 20% opacity
        draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 50))

        # Rotate watermark layer diagonally
        rotated_watermark = watermark_layer.rotate(45, expand=True)

        # Resize rotated watermark back to original image size
        rotated_watermark = rotated_watermark.resize(image.size)

        # Combine watermark with original image
        watermarked = Image.alpha_composite(image, rotated_watermark)
        watermarked = watermarked.convert("RGB")  # convert back to RGB for PNG/JPG

        # Save the watermarked image
        watermarked.save(output_image, "PNG")
        print(f"✅ Watermarked image saved as: {output_image}")

    except Exception as e:
        print(f"❌ Error adding watermark: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python watermark_image.py <input_image> [output_image] [watermark_text]")
        sys.exit(1)

    input_image = sys.argv[1]
    output_image = sys.argv[2] if len(sys.argv) > 2 else None
    watermark_text = sys.argv[3] if len(sys.argv) > 3 else "For Loan Use Only"

    add_diagonal_watermark(input_image, output_image, watermark_text)

if __name__ == "__main__":
    main()
