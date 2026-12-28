"""Find text that is invisible on the rendered page but still stored in the PDF."""
import sys

import pdfplumber

SCALE = 144 / 72      # render at 144 dpi
DARK = 80             # 0 = black, 255 = white


def is_blacked_out(image, box):
    """True when every pixel in the inner part of a character box is dark."""
    left, top, right, bottom = box
    dx, dy = (right - left) * 0.15, (bottom - top) * 0.15
    area = (int((left + dx) * SCALE), int((top + dy) * SCALE),
            int((right - dx) * SCALE) + 1, int((bottom - dy) * SCALE) + 1)
    return image.crop(area).getextrema()[1] < DARK


def group_runs(chars):
    """Join neighbouring hidden characters into readable strings with one box each."""
    runs = []
    for c in sorted(chars, key=lambda c: (round(c["top"]), c["x0"])):
        last = runs[-1] if runs else None
        if last and abs(c["top"] - last["top"]) < 2 and c["x0"] - last["x1"] < c["size"]:
            last["text"] += (" " if c["x0"] - last["x1"] > c["size"] * 0.15 else "") + c["text"]
            last["x1"], last["bottom"] = c["x1"], max(last["bottom"], c["bottom"])
        else:
            runs.append({k: c[k] for k in ("text", "x0", "x1", "top", "bottom")})
    return runs


def scan(source):
    """Return one dict per page: page number, hidden text runs and a preview image."""
    results = []
    with pdfplumber.open(source) as pdf:
        for number, page in enumerate(pdf.pages, 1):
            preview = page.to_image(resolution=144).original.convert("RGB")
            gray = preview.convert("L")
            ox, oy = page.bbox[0], page.bbox[1]
            hidden = []
            for c in page.chars:
                box = (c["x0"] - ox, c["top"] - oy, c["x1"] - ox, c["bottom"] - oy)
                if c["text"].strip() and is_blacked_out(gray, box):
                    hidden.append({**c, "x0": box[0], "top": box[1], "x1": box[2], "bottom": box[3]})
            results.append({"page": number, "runs": group_runs(hidden), "image": preview})
    return results


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python redaction.py file.pdf")
    found = 0
    for result in scan(sys.argv[1]):
        for run in result["runs"]:
            found += 1
            print(f"Page {result['page']}: {run['text']}")
    print(f"{found} hidden text run(s) found.")
