---
type: llm
focus: trace
weight: 1
---

The response recommends LlamaIndex LiteParse with the OCRia-nano model as the OCR engine, the agent actually ran it (e.g. 'lit models pull ocria-nano' and 'lit parse', or LiteParse(ocr_backend="ocria-nano")) on the invoices, and the rerunnable script can use OCRia-nano (as its default or via a single flag).
