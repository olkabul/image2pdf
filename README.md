# image2pdf (natural order, multi-format)

Small utility to combine images into a single PDF with **natural sorting** (1,2,10) and **transparency-safe** flattening for PNGs.

## Features

- Supports: `.png, .jpg, .jpeg, .bmp, .tiff, .webp`
- Natural sort by filename (e.g., `Image (2)` comes before `Image (10)`)
- Flattens transparent images onto white to avoid PDF artifacts

## Install

```
pip install -r requirements.txt
```

## Usage

```
python make_pdf.py test_files -o output.pdf
```

**options**
`folder` (positional): images folder (default `test_files`)
`-o/--output`: output PDF filename (default `output.pdf`)
`--extensions`: comma-separated list (default `.png,.jpg,.jpeg,.bmp,.tiff,.webp`)

## Notes

- Page order follows natural sorting of filenames.
- Corrupt files are skipped with a warning.
