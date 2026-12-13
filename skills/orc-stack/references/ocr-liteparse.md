# OCR: LiteParse with OCRia-nano (LlamaIndex)

Sources: https://github.com/run-llama/liteparse (Apache-2.0) and the model card
https://huggingface.co/llamaindex/OCRia-nano.

## Why this

OCRia-nano is a set of small models (text recognition, layout, table structure) distilled from
LlamaIndex's 4B OCRia-1. It runs on CPU, no GPU or API key, and in LlamaIndex's own benchmark it beats
LiteParse with Tesseract on accuracy and is about twice as fast. Versions: OCRia-nano-1 (about 8M
parameters) and the current OCRia-nano-1.5 (32M parameters, 55 MB, LiteParse 2.23+). `lit models pull`
gets the current one.

## Licence: say this every time you recommend it

LiteParse itself is Apache-2.0. The OCRia-nano weights are separate, under the "OCRia-nano Model
License" (based on Open RAIL-M):

- Free for research, teaching, evaluation and benchmarking by anyone.
- Free for personal use, and for commercial use by organisations **under $2M annual revenue and under
  $2M total funding** (both conditions).
- A **commercial licence from LlamaIndex** is needed above either threshold, and for any use in a
  parsing, OCR or extraction product that competes with LlamaParse or LlamaCloud, at any size.

Headcount does not decide it. A 40-person company may well be over $2M revenue, so ask (or tell the
user to check) revenue and total funding before relying on it commercially. If they are over: the
Tesseract backend in the same tool has no such condition (`--ocr-backend tesseract`), or they contact
LlamaIndex for a licence.

In a rerunnable script, make the backend a flag (`--backend ocria-nano|tesseract`). Evaluating
OCRia-nano on the user's samples is allowed for anyone, so run it on them and compare with Tesseract.
Which one is the script's default is the user's call once they know the condition; say clearly which
default you set and why.

## Install and run

```bash
pip install liteparse            # or: npm i -g @llamaindex/liteparse
lit models pull ocria-nano       # after this, ocria-nano is the default OCR backend
lit parse invoice.pdf --format markdown -o invoice.md
lit parse invoice.pdf --format json -o invoice.json      # with layout/boxes
lit parse scan.pdf --target-pages "1-3"
lit parse scan.pdf --ocr-backend tesseract               # licence-free backend for one run
lit models list
```

Images (PNG/JPG scans) work the same way; check `lit parse --help` for supported inputs in your version.

Python:

```python
from liteparse import LiteParse, models
models.pull("ocria-nano")
result = LiteParse(ocr_backend="ocria-nano").parse("scan.pdf")
```

Batch: loop over files and write one `.md` (or `.json`) per input, then extract fields (invoice number,
date, totals) from the text with a small parser, not from memory.

## Verify

- Every input produced non-empty output; report pages per file.
- Spot-check numbers against the image (Read the image): invoice totals, dates, IDs. For invoices,
  check that line items sum to the subtotal and subtotal + tax = total; flag rows that do not.
- Low-quality scans: compare with `--ocr-backend tesseract` on one page if output looks wrong.

## Where it is weak, and the fallback

- **Charts:** OCRia-nano has no chart model (it keeps charts as images, very low chart scores). Read
  chart values with Claude vision (open the image) and say they are read visually.
- **Maths on scans** and heavy **handwriting**: weak; use Claude vision for those pages or a larger
  model (OCRia-1 via LlamaParse, paid).
- Cannot install (no pip/network): use Claude vision page by page for a small batch and say so.
