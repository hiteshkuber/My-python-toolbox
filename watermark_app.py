#!/usr/bin/env python3
import sys
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io

def create_watermark(watermark_text):
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica-Bold", 40)
    c.setFillGray(0.8, 0.35)  # gray + semi-transparent
    c.saveState()
    c.translate(300, 400)   # move to page center
    c.rotate(45)            # rotate text diagonally
    c.drawCentredString(0, 0, watermark_text)
    c.restoreState()
    c.save()
    packet.seek(0)
    return PdfReader(packet).pages[0]

def add_watermark(input_pdf, output_pdf, watermark_text="For Bank Use Only 2025"):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()
    watermark = create_watermark(watermark_text)

    for page in reader.pages:
        page.merge_page(watermark)
        writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)

def main():
    if len(sys.argv) < 2:
        print("Usage: python watermark_app.py input.pdf [output.pdf] [watermark_text]")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_pdf = sys.argv[2] if len(sys.argv) > 2 else "watermarked.pdf"
    watermark_text = sys.argv[3] if len(sys.argv) > 3 else "For Bank Use Only 2025"

    add_watermark(input_pdf, output_pdf, watermark_text)
    print(f"✅ Watermarked PDF saved as: {output_pdf}")

if __name__ == "__main__":
    main()
