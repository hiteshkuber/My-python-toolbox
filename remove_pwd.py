#!/usr/bin/env python3
import argparse
import os
import sys
import pikepdf

def remove_password(input_path, password, output_path=None, overwrite=False):
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if output_path is None:
        base, ext = os.path.splitext(input_path)
        output_path = base + "_unlocked" + ext

    if os.path.exists(output_path) and not overwrite:
        raise FileExistsError(f"Output file exists: {output_path}. Use --overwrite to replace.")

    try:
        # open with password; pikepdf will raise if password incorrect
        with pikepdf.open(input_path, password=password) as pdf:
            pdf.save(output_path)
    except pikepdf._qpdf.PasswordError:
        raise ValueError("Password incorrect or PDF can't be opened with provided password.")
    except Exception as e:
        raise RuntimeError(f"Failed to process PDF: {e}")

    return output_path

def main():
    parser = argparse.ArgumentParser(description="Remove password from an encrypted PDF (pikepdf).")
    parser.add_argument("input", help="Path to input (encrypted) PDF")
    parser.add_argument("password", help="Password for the PDF")
    parser.add_argument("-o", "--output", help="Path for unlocked output PDF (optional)")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite output if exists")
    args = parser.parse_args()

    try:
        out = remove_password(args.input, args.password, args.output, args.overwrite)
        print(f"Unlocked PDF saved to: {out}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
