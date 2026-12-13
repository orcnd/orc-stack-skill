# Test notes

- Model: claude-sonnet via `claude -p --model sonnet`, for the runs and the grading.
- Iteration 1 ran all 3 cases with and without the skill.
- Assertion change after iteration 1: OCR assertion 1 first required OCRia-nano to be the script's
  default backend. The with-skill run ran OCRia-nano on the invoices, built the script with a
  `--backend` flag, and kept Tesseract as the default until the user confirms they meet the licence
  condition. That is a sound choice, so the assertion now asks for "recommended, actually run, and
  usable from the script via its default or one flag". Both OCR runs from iteration 1 were regraded
  with the new wording.
- The OCR without-skill run hit the account's usage limit at its final step, so it has no final
  message. Its output files (invoices.csv, a Swift Vision OCR program) are complete. The first grading
  attempt also hit the limit. After the limit reset, both OCR runs were regraded with the same Sonnet
  grader (`--grade-only`). The builder's hand grades, made in the meantime, matched exactly.
- Iteration 2 reran only the case the skill change was aimed at (logo-to-editable-svg, with skill).
  The other runs were carried over from iteration 1 unchanged.
