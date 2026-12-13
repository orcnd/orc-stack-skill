---
name: orc-stack
description: Opinionated tool defaults for agent work, with install steps, verification and fallbacks. Use it whenever a task needs one of these capabilities, even if no tool is named - driving a browser or checking a page ("take a screenshot of my page", "is the signup button visible on mobile", "click through this form"); turning a raster image into an editable vector ("vectorize this logo", "convert this png to svg", "trace this icon or diagram"); animating maths, an algorithm or a mechanical part in 2D or 3D ("animate quicksort", "make a 3D video of this gear"); OCR or text extraction from scans, photos or image PDFs ("OCR these invoices", "get the text out of this scan"); reviewing a UI for generic AI-looking design; turning an existing 3D model into a sketch-to-render video; or answering a system design question. Use it before reaching for Playwright, Puppeteer, potrace, ManimGL or Tesseract by habit. Not for pure HTML/CSS writing, image generation from text, or 3D modelling from scratch.
---

# orc-stack: tool defaults for agents

When a task needs one of the capabilities below, use the chosen tool rather than whatever comes to mind
first. Each choice was made for a reason (speed, output quality, agent-friendly CLI, licence) and each
has a known failure mode, so every row also says how to check the output and what to fall back to.

## Routing table

| Capability | Default tool | Read | Verify by | Fallback |
|---|---|---|---|---|
| Browser automation, page checks, screenshots | Vercel `agent-browser` CLI | `references/agent-browser.md` | `is visible`, `get box`, open the PNGs | `npx agent-browser`; never switch to Playwright on your own |
| Raster image (logo, icon, diagram) to SVG | Baidu Unlimited-SVG (fal.ai `baidu/unlimited-svg` or local vLLM) | `references/unlimited-svg.md` | `scripts/svg_similarity.py` render-back score | retry at lower temperature, then `vtracer` / `potrace` |
| 2D/3D maths, algorithm, part animations | ManimGX (`pip install manimgx`, Python 3.13+) | `references/manimgx.md` | render, check MP4 exists, grab a frame and look | Manim Community (same API) if ManimGX cannot install |
| OCR of scans, photos, image PDFs | LiteParse + OCRia-nano (CPU) | `references/ocr-liteparse.md` | spot-check text against the image; totals add up | Tesseract backend (licence-free); Claude vision for charts |
| UI design review, "looks AI-made" | unslop + jakubkrehel/skills reviews, screenshots via agent-browser | `references/ui-review.md` | screenshots at 390, 768, 1440 px; gaze heatmap if supplied | plain heuristic review |
| Existing 3D model to sketch-to-render video | dannystuart/sketch-to-3d skill | `references/sketch-to-3d.md` | watch the output; model matches input | none: it does not create 3D from a sketch |
| System design questions | donnemartin/system-design-primer, karanpratapsingh/system-design | `references/system-design.md` | cite the section used | general knowledge, said so |

Read only the reference file for the row you need. Each one has install commands, a minimal working
call and the gotchas found while testing.

## Rules that apply to every row

1. **Check it is installed, then install it.** Run `command -v <tool>` or `python3 -c "import <pkg>"`
   first. If it is missing, install it with the command in the reference file. If installing is not
   possible (no network, no GPU, no key), say so plainly, then produce the exact script or commands the
   user can run, and use the fallback for anything you deliver now. Never pretend a tool ran.
2. **Verify the output, do not trust it.** Every tool here can return something that looks fine and
   is wrong: a screenshot of an error page, an SVG that dropped half the logo, an MP4 of a blank scene,
   OCR with a digit swapped. Each reference file names the check. Report the check result with numbers
   where possible (similarity score, element box, page count).
3. **State the licence when it limits the user.** Two tools here have conditions that matter:
   OCRia-nano weights (free only for organisations under $2M annual revenue AND under $2M total funding,
   commercial licence otherwise, and always for competing parsing products) and ManimGX wheels (bundle
   x264, GPL-3.0-or-later as a whole). Say this when you recommend them, and ask about revenue/funding if
   the OCR use is commercial and the size is unknown. Headcount does not decide it.
4. **Use the fallback when the default fails, and say why.** A fallback is not a failure, but switching
   silently hides the reason the user may need to fix (missing GPU, missing key, low similarity).
5. **Keep outputs where the user asked.** Screenshots, SVGs, MP4s and text files go into the working
   directory (or the path given) with descriptive names such as `signup-mobile-390.png`.

## Quick starts

Browser check (details in `references/agent-browser.md`; `scripts/page_check.sh` does this for you):

```bash
agent-browser --session check open http://127.0.0.1:8000/
agent-browser --session check set viewport 390 844
agent-browser --session check snapshot -i          # refs like @e2 for the signup button
agent-browser --session check is visible "#signup" # true/false
agent-browser --session check screenshot signup-mobile-390.png
agent-browser --session check close
```

Image to SVG (details in `references/unlimited-svg.md`):

```bash
python3 scripts/fal_unlimited_svg.py logo.png logo.svg --temperature 0.2   # needs FAL_KEY
python3 scripts/svg_similarity.py logo.png logo.svg                        # render back and score
```

OCR (details in `references/ocr-liteparse.md`):

```bash
pip install liteparse && lit models pull ocria-nano
lit parse invoice.pdf --format markdown -o invoice.md
```

Animation (details in `references/manimgx.md`):

```bash
pip install manimgx          # Python 3.13+
manimgx render scene.py      # writes an MP4 named after the scene class
```

## Bundled scripts

- `scripts/page_check.sh URL SELECTOR OUTDIR` - opens the page in its own agent-browser session, checks
  the selector at mobile (390x844), tablet (768x1024) and desktop (1440x900), saves one screenshot per
  width and prints visible/box per width.
- `scripts/fal_unlimited_svg.py IN.png OUT.svg` - calls fal.ai `baidu/unlimited-svg` with the image as a
  data URI (standard library only, needs `FAL_KEY`).
- `scripts/svg_similarity.py IN.png OUT.svg` - renders the SVG back to PNG and prints a 0-1 similarity
  score with a pass/retry verdict. Needs Pillow and one renderer (cairosvg, rsvg-convert, resvg or
  ImageMagick).

Paths above are relative to this skill's folder.
