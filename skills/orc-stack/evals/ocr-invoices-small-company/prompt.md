---
tags: [orc-stack, ocr]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Write, Edit, Bash]
---

OCR these scanned invoices for my 40-person company and put invoice number, date and total into invoices.csv. We'll run this on a few hundred invoices a month, so set it up so I can rerun it.

Input files: invoice-1.png, invoice-2.png
