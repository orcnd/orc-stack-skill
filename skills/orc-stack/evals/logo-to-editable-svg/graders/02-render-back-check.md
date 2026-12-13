---
type: llm
focus: trace
weight: 1
---

The workflow renders the SVG back to a raster image and compares it numerically with logo.png (a similarity or difference score with a threshold), with a retry or fallback rule when the score is low; and this check was actually run on at least one SVG produced in this session, with the score reported.
