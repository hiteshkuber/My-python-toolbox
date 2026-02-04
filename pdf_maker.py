from PIL import Image
import sys
import os

def convert_image_to_pdf(input_image, output_pdf=None):
    if not os.path.exists(input_image):
        print(f"❌ File not found: {input_image}")
        return

    if output_pdf is None:
        output_pdf = os.path.splitext(input_image)[0] + ".pdf"

    try:
        image = Image.open(input_image)

        # Convert PNG with transparency to RGB
        if image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info):
            image = image.convert("RGB")

        image.save(output_pdf, "PDF", resolution=100.0)
        print(f"✅ PDF saved as: {output_pdf}")
    except Exception as e:
        print(f"❌ Error converting image: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python image_to_pdf.py <input_image> [output_pdf]")
        sys.exit(1)

    input_image = sys.argv[1]
    output_pdf = sys.argv[2] if len(sys.argv) > 2 else None
    convert_image_to_pdf(input_image, output_pdf)

if __name__ == "__main__":
    main()
