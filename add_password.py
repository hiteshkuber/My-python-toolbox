#!/usr/bin/env python3
import argparse
import os
import sys
import getpass
import pikepdf

def add_password(input_path, password, output_path=None, overwrite=False, owner_password=None):
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # default output file
    if output_path is None:
        base, ext = os.path.splitext(input_path)
        output_path = base + "_protected" + ext

    if os.path.exists(output_path) and not overwrite:
        raise FileExistsError(f"Output file exists: {output_path} (use --overwrite to replace)")

    # If owner_password is not provided, use same as user password (common choice)
    if owner_password is None:
        owner_password = password

    # open the (unprotected) PDF and save with encryption
    try:
        with pikepdf.open(input_path) as pdf:
            enc = pikepdf.Encryption(user=password, owner=owner_password, R=4)  # R=4 -> 128-bit AES
            pdf.save(output_path, encryption=enc)
    except Exception as e:
        raise RuntimeError(f"Failed to protect PDF: {e}")

    return output_path

def main():
    parser = argparse.ArgumentParser(description="Add password to an unprotected PDF (pikepdf).")
    parser.add_argument("input", help="Path to input PDF (not password-protected)")
    parser.add_argument("password", nargs="?", help="Password to set (omit to prompt securely)")
    parser.add_argument("-o", "--output", help="Path for password-protected output PDF")
    parser.add_argument("--owner-password", help="Owner password (optional; defaults to same as user password)")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite output if exists")
    args = parser.parse_args()

    pwd = args.password or getpass.getpass("Enter new PDF password: ")
    try:
        out = add_password(args.input, pwd, args.output, args.overwrite, args.owner_password)
        print(f"Password-protected PDF saved to: {out}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
