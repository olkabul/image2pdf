from PIL import Image
import os
import re
from typing import List


def natural_sort_key(s: str):
    """Key for natural sorting: '2' < '10'."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def collect_images(folder: str, extensions: tuple) -> List[str]:
    """Return image filenames in natural order, filtered by extensions."""
    names = [f for f in os.listdir(folder) if f.lower().endswith(extensions)]
    return sorted(names, key=natural_sort_key)


def load_image_rgb(path: str) -> Image.Image:
    """
    Open image and convert to RGB.
    If it has transparency, flatten onto a white background for PDF safety.
    """
    im = Image.open(path)
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        alpha = im.split()[-1] if im.mode != "P" else im.convert("RGBA").split()[-1]
        bg.paste(im, mask=alpha)
        return bg
    return im.convert("RGB")


def save_as_pdf(images: List[Image.Image], output: str):
    """Save a list of PIL Images as a single PDF."""
    images[0].save(output, save_all=True, append_images=images[1:])
