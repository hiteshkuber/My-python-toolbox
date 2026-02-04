from PIL import Image

def jpeg_to_png():
    # Ask user for input file
    input_file = input("Enter the path to the JPEG image: ")
    
    # Auto-generate output name (same name but .png extension)
    if input_file.lower().endswith(".jpg") or input_file.lower().endswith(".jpeg"):
        output_file = input_file.rsplit(".", 1)[0] + ".png"
    else:
        print("Please provide a .jpg or .jpeg file")
        return

    try:
        with Image.open(input_file) as img:
            img.save(output_file, "PNG")
            print(f"✅ Converted {input_file} → {output_file}")
    except Exception as e:
        print(f"❌ Error: {e}")

# Run the converter
jpeg_to_png()
