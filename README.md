# orc-stack

![demo](docs/demo.gif)

A Claude skill that picks a tool for common agent capabilities and says how to use it. When a task
needs a browser, a raster image turned into SVG, a maths or algorithm animation, or OCR, the agent uses a
chosen tool. It knows how to install and call the tool, checks the output, and falls back openly when
the tool cannot run. Without the skill, agents tend to grab whatever is at hand: a hand-rolled Chrome
DevTools script, a pixel tracer, macOS Vision. They skip the output check and don't mention licence
conditions that matter.

## Install

- Plugin marketplace: `/plugin marketplace add orcnd/orc-stack-skill`, then
  `/plugin install orc-stack@orc-stack-skill`
- Skills CLI: `npx skills add orcnd/orc-stack-skill`
- Manual: copy `skills/orc-stack` to `~/.claude/skills/`

## Usage examples

- "Serve index.html and check that the signup button is visible on mobile and desktop. Save screenshots."
- "Turn logo.png into an SVG I can edit."
- "OCR these scanned invoices and put the invoice number, date and total into a CSV."
- "Animate quicksort on an array of 8 bars."
- "Make a 3D video of this gear rotating."
- "Review this landing page. It looks AI-made."
- "How would you design a URL shortener for 100M links?"

## How it works

`SKILL.md` is a routing table. Each row names a capability, the default tool, the reference file to
read, how to verify the output, and the fallback:

| Capability | Default | Fallback |
|---|---|---|
| Browser automation, screenshots | Vercel agent-browser | npx agent-browser |
| Raster to SVG | Baidu Unlimited-SVG (fal.ai or local vLLM) | vtracer / potrace |
| Maths and algorithm animations | ManimGX | Manim Community |
| OCR | LiteParse + OCRia-nano | Tesseract backend, Claude vision for charts |
| UI design review | unslop + jakubkrehel/skills, agent-browser screenshots | heuristic review |
| Sketch-to-render video of an existing model | dannystuart/sketch-to-3d | none |
| System design | system-design-primer, karanpratapsingh/system-design | general knowledge |

The bundled scripts do the checks that are easy to get wrong by hand:

- `scripts/page_check.sh`: checks an element's visibility, box and fold position at 390, 768 and 1440
  px, and saves a screenshot at each width.
- `scripts/fal_unlimited_svg.py`: calls the fal.ai `baidu/unlimited-svg` endpoint using only the
  standard library.
- `scripts/svg_similarity.py`: renders the SVG back, scores it against the source from 0 to 1, and
  returns PASS or RETRY.

Install commands were checked against each tool's README in December 2026, and the agent-browser
commands against its CLI help (version 0.45).

## Tests

Three cases, each run once with the skill and once without, on claude-sonnet via `claude -p`. Sonnet
also did the grading. Final iteration:

| Case | With skill | Without skill |
|---|---|---|
| Signup button on mobile and desktop, with screenshots | 4/4 | 3/4 |
| PNG logo to an editable SVG, with a render-back check | 4/4 | 1/4 |
| OCR of scanned invoices for a 40-person company | 4/4 | 1/4 |

Overall pass rate: 92% in iteration 1 and 100% in iteration 2 with the skill, 42% without. See
`results/` for the benchmark tables and notes, including one assertion that was reworded after
iteration 1.

To re-run the tests, run `claude plugin eval skills/orc-stack --allow-tools Write,Edit,Bash --scaffold`
from the repo root. This makes real, billed model runs.

## Credits and licences

The skill points to these third-party projects. It bundles none of their code.

- agent-browser by Vercel Labs.
- Unlimited-SVG by Baidu (MIT).
- ManimGX by Academa Labs. Its code is MIT, but the wheels bundle x264 and are GPL-3.0-or-later as a
  whole.
- LiteParse by LlamaIndex (Apache-2.0). The OCRia-nano weights have their own licence, based on Open
  RAIL-M. Commercial use is free only for organisations under $2M annual revenue and under $2M total
  funding. Larger organisations, and any competing parsing product, need a commercial licence.
- unslop by Damir Sokolovsky (CC BY 4.0), jakubkrehel/skills, and dannystuart/sketch-to-3d.
- donnemartin/system-design-primer and karanpratapsingh/system-design.

This repository is MIT licensed.

## Limitations

- The test machine had no FAL_KEY and no NVIDIA GPU, so the Unlimited-SVG model path was never run end
  to end. The tests check that the agent writes a correct script, renders the result back, and stays
  honest about which method made the SVG.
- ManimGX is not covered by a test. Its reference gives a minimal scene and tells the agent to check
  `manimgx render --help` for flags.
- The UI review, sketch-to-3d and system design rows are pointers to other projects, and their
  behaviour depends on those projects.
- These tools change quickly. If a command fails, the agent is told to read the tool's own help or
  README instead of guessing.
