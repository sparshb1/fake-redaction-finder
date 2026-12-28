# Fake Redaction Finder

Drawing a black box over text does not delete it. This tool finds text that is invisible on the page but still stored inside a PDF, and shows exactly what would leak.

![The app revealing hidden text](docs/screenshot.png)

## Features
- Catches text hidden under dark covers, such as black rectangles
- Runs locally, with Streamlit usage statistics turned off
- Outlines each leak on a page preview and shows the recovered text
- Ignores readable light-on-dark text, such as table headers
- JSON report, plus a command-line mode

## Run
Requires Python 3.10 or newer.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

Upload `sample.pdf` to try it. Command line: `python redaction.py sample.pdf`. Tests: `python -m pytest`.

## How it works
1. Render each page as an image.
2. Read every text character and its position from the PDF.
3. If the area where a character should appear is uniformly dark, the text is in the file but you cannot see it.

## Project files
| File | Purpose |
|---|---|
| `redaction.py` | Detection logic and command line |
| `app.py` | Web interface |
| `make_sample.py` | Regenerates the fictional `sample.pdf` |
| `test_redaction.py` | Checks detection on the sample |

## Limitations
- Only dark covers are detected, not white boxes, coloured covers, off-page text or metadata.
- Partly covered characters are missed.
- Scanned pages with no text layer have nothing to recover.
- A clean result does not prove a document is safe.

## Responsible use
Use it to check your own documents before sharing, or files you are authorised to review.
