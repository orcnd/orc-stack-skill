# Unlimited-SVG (Baidu) for raster to SVG

Source: https://github.com/baidu/Unlimited-SVG (MIT). Weights: Hugging Face `baidu/Unlimited-SVG`.
Hosted: fal.ai endpoint `baidu/unlimited-svg`.

## Why this

Tracers (potrace, vtracer) follow pixel edges and give thousands of jagged paths. Unlimited-SVG is a
vision-language model that writes SVG code: shapes, groups and text that a person can edit. It is good
at logos, icons, diagrams and charts. It loses fine detail (thin strokes, small text, gradients) and can
loop on photos, so its output must always be rendered back and compared.

## Option A: hosted on fal.ai (no GPU needed; works on macOS)

Needs `FAL_KEY` in the environment. Billing is per 1,000 output tokens.

Input fields: `image_url` (required; a URL or a data URI), `temperature` (default 0.5; use 0-0.3 for
logos, CAD, charts and diagrams, 0.5-0.8 for photos and shaded art), `max_tokens` (default 30720),
`seed`, `sync_mode`. Output: `image` (a File with `url`), `seed`, `output_tokens`.

```bash
python3 scripts/fal_unlimited_svg.py logo.png logo.svg --temperature 0.2
```

The script posts to `https://fal.run/baidu/unlimited-svg` with header `Authorization: Key $FAL_KEY` and
downloads the SVG from `image.url`. The official JS client is equivalent:

```js
import { fal } from "@fal-ai/client";   // npm install --save @fal-ai/client
const result = await fal.subscribe("baidu/unlimited-svg", { input: { image_url, temperature: 0.2 } });
```

Python client alternative: `pip install fal-client`, then
`fal_client.subscribe("baidu/unlimited-svg", arguments={"image_url": url})` (`fal_client.upload_file`
gives a URL for a local file). Check the fal docs if the client API has changed.

## Option B: local with vLLM (x86-64 Linux, NVIDIA GPU with BF16)

From the README (pinned versions there; check the README before running, the pins move):

```bash
uv venv .venv-svg-vllm --python 3.12
uv pip install --python .venv-svg-vllm/bin/python vllm torch openai pillow   # use the README's pins
# The README has a required Python snippet that patches BASE_SIZE / IMAGE_SIZE / CROP_MODE in the
# installed vLLM package. Run it before serving.
vllm serve baidu/Unlimited-SVG --served-model-name Unlimited-SVG --trust-remote-code \
  --max-model-len 32768 --max-num-seqs 1 --host 127.0.0.1 --port 10000
.venv-svg-vllm/bin/python infer_vllm.py /path/to/image.png    # client script from the README
```

- Prompt: the image plus the text `<image> SVG:`.
- Preprocess: composite transparency onto white, pad to 2048x2048 (long edge 2048, gray canvas).
- Sampling: `temperature=0`, `top_p=1`, `top_k=0`, `max_tokens=30000`, `repetition_penalty=1`.
- A Transformers path (`infer_hf.py`, writes `output.svg` and raw `output.txt`) is also in the README.
- Output only counts if it holds a complete `<svg>...</svg>`; otherwise read the raw text.

Not on macOS or without a GPU: use Option A.

## Verify: render back and compare (always)

```bash
pip install pillow cairosvg        # or have rsvg-convert, resvg or ImageMagick on PATH
python3 scripts/svg_similarity.py logo.png logo.svg --out-render logo.render.png
```

Prints `similarity=0.93 verdict=PASS` or `RETRY`. Score = mean of a pixel score and an edge score on a
256 px grayscale, composited on white. Default threshold 0.90 for logos and icons, lower (about 0.80)
is acceptable for diagrams with small text. Also look at the render yourself: a high score can hide a
missing small word.

## Retry and fallback order

1. Check the SVG parses and has `<svg` and a `viewBox`. If truncated, raise `max_tokens`.
2. Score below threshold: retry once at `temperature 0` (or 0.2 with a new seed); for photos, raise to
   0.6 to break loops.
3. Still low: fall back to a tracer and say so.
   - `pip install vtracer` then `python3 -c "import vtracer; vtracer.convert_file('logo.png','logo.trace.svg')"`
     (vtracer 1.0 API; older 0.6.x used `vtracer.convert_image_to_svg_py(in, out, colormode='color')`).
   - Black-and-white art: `potrace` (`magick logo.png logo.pbm && potrace -s logo.pbm -o logo.svg`).
   - Score the fallback too and hand the user the better one, with both scores.
4. No FAL_KEY and no GPU: still hand over the model path, because the user may have a key elsewhere.
   Copy `scripts/fal_unlimited_svg.py` and `scripts/svg_similarity.py` next to the output (or quote
   them) and print the exact two commands with `export FAL_KEY=...`. Then deliver an SVG now with the
   fallback (a tracer, or hand-written shapes for very simple geometric logos, which are easier to edit
   than traced paths), score it, and say which method made it.

A hand-written or traced SVG is fine as the delivered file; skipping the Unlimited-SVG command is not,
because the user asked for something they can rerun on harder images.

Licence note: Unlimited-SVG code is MIT. Check the Hugging Face model card for the weights' terms
before shipping it inside a product.
