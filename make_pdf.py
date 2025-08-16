#!/usr/bin/env python3
import os
import argparse
from typing import List
from helpers import collect_images, load_image_rgb, save_as_pdf


def main():
    parser = argparse.ArgumentParser(
        description="Combine images into a single PDF (natural order)."
    )
    parser.add_argument("folder", nargs="?", default="test_files", help="Images folder")
    parser.add_argument("-o", "--output", default="output.pdf", help="Output PDF file")
    parser.add_argument(
        "--extensions",
        default=".png,.jpg,.jpeg,.bmp,.tiff,.webp",
        help="Comma-separated list of extensions to include",
    )
    args = parser.parse_args()

    folder = args.folder
    exts = tuple(ext.strip().lower() for ext in args.extensions.split(","))

    if not os.path.isdir(folder):
        print(f"✗ Folder not found: {folder}")
        return

    files = collect_images(folder, exts)
    if not files:
        print("✗ No image files found in the folder.")
        return

    opened: List = []
    used: List[str] = []
    for fname in files:
        path = os.path.join(folder, fname)
        try:
            opened.append(load_image_rgb(path))
            used.append(fname)
        except Exception as e:
            print(f"⚠ Skipping '{fname}' ({e})")

    if not opened:
        print("✗ No valid images to save.")
        return

    save_as_pdf(opened, args.output)
    print(f"✓ PDF created: {args.output}")
    print(f"   Pages: {len(opened)}")
    print("   Included (in order):")
    for f in used:
        print(f"   - {f}")


if __name__ == "__main__":
    main()
