<p align="center"><img src="assets/header.svg" alt="orc-stack: each kind of job is switched onto the track of one chosen tool, with install steps, output checks and fallbacks" width="100%"></p>

Agents grab whatever tool is at hand. A hand-rolled Chrome DevTools script, a pixel tracer, macOS Vision.
They skip the output check and forget the licence terms.
orc-stack is a switchboard: each kind of job goes onto one chosen tool's track, gets checked, and falls back openly.

## Install

- Plugin marketplace: `/plugin marketplace add orcnd/orc-stack-skill`, then
  `/plugin install orc-stack@orc-stack-skill`
- Skills CLI: `npx skills add orcnd/orc-stack-skill`
- Manual: copy `skills/orc-stack` to `~/.claude/skills/`

## The switchyard

`SKILL.md` is a routing table. Each row names a job, the default tool, the reference file to read,
how to check the output, and the fallback.

<p align="center"><img src="assets/switchyard.svg" alt="Seven jobs, each with a default tool and a fallback: browser to agent-browser, raster to SVG to Unlimited-SVG, maths animation to ManimGX, OCR to LiteParse with OCRia-nano, UI review to unslop and jakubkrehel/skills, sketch-to-render video to sketch-to-3d, system design to system-design-primer" width="100%"></p>

<details>
<summary>The full routing table</summary>

| Capability | Default | Fallback |
|---|---|---|
| Browser automation, screenshots | Vercel agent-browser | npx agent-browser |
| Raster to SVG | Baidu Unlimited-SVG (fal.ai or local vLLM) | vtracer / potrace |
| Maths and algorithm animations | ManimGX | Manim Community |
| OCR | LiteParse + OCRia-nano | Tesseract backend, Claude vision for charts |
| UI design review | unslop + jakubkrehel/skills, agent-browser screenshots | heuristic review |
| Sketch-to-render video of an existing model | dannystuart/sketch-to-3d | none |
| System design | system-design-primer, karanpratapsingh/system-design | general knowledge |

Install commands were checked against each tool's README in December 2026, and the agent-browser
commands against its CLI help (version 0.45).

</details>

## How a job runs

<p align="center"><img src="assets/how-it-works.svg" alt="Match the task to a row, check the tool is installed, run it, verify the output, deliver with the check result and licence limits. If it cannot install, say why, hand over the script and use the fallback. If the check fails, retry or fall back and say why." width="100%"></p>

## Signal-box checks

Three bundled scripts do the checks that are easy to get wrong by hand.

| Script | What it checks |
|---|---|
| `scripts/page_check.sh` | An element's visibility, box and fold position at 390, 768 and 1440 px. Saves a screenshot at each width. |
| `scripts/fal_unlimited_svg.py` | Calls the fal.ai `baidu/unlimited-svg` endpoint with the standard library only. |
| `scripts/svg_similarity.py` | Renders the SVG back, scores it against the source from 0 to 1, and returns PASS or RETRY. |

## Calling a train

Ask in plain words. The skill picks the track.

- "Serve index.html and check that the signup button is visible on mobile and desktop. Save screenshots."
- "Turn logo.png into an SVG I can edit."
- "OCR these scanned invoices and put the invoice number, date and total into a CSV."
- "Animate quicksort on an array of 8 bars."
- "Make a 3D video of this gear rotating."
- "Review this landing page. It looks AI-made."
- "How would you design a URL shortener for 100M links?"

## Test runs

<p align="center"><img src="assets/results.svg" alt="Test results: with the skill 100% in iteration 2, without 42%" width="100%"></p>

Three cases, each run once with the skill and once without, on claude-sonnet via `claude -p`.
Sonnet also did the grading.
With the skill: 92% in iteration 1, 100% in iteration 2. Without: 42%.
One OCR assertion was reworded after iteration 1, and both OCR runs were regraded with the new wording.
Iteration 2 reran only the logo case with the skill. The other runs carried over from iteration 1.

<details>
<summary>Per case, and how to re-run</summary>

| Case | With skill | Without skill |
|---|---|---|
| Signup button on mobile and desktop, with screenshots | 4/4 | 3/4 |
| PNG logo to an editable SVG, with a render-back check | 4/4 | 1/4 |
| OCR of scanned invoices for a 40-person company | 4/4 | 1/4 |

See `results/` for the benchmark tables and notes.

To re-run the tests, run `claude plugin eval skills/orc-stack --allow-tools Write,Edit,Bash --scaffold`
from the repo root. This makes real, billed model runs.

</details>

## Where the line ends

- The test machine had no FAL_KEY and no NVIDIA GPU. The Unlimited-SVG model path was never run end
  to end. The tests check that the agent writes a correct script, renders the result back, and stays
  honest about which method made the SVG.
- ManimGX is not covered by a test. Its reference gives a minimal scene and tells the agent to check
  `manimgx render --help` for flags.
- The UI review, sketch-to-3d and system design rows point to other projects. Their behaviour depends
  on those projects.
- These tools change quickly. If a command fails, the agent is told to read the tool's own help or
  README instead of guessing.

## Credits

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

## License

This repository is MIT licensed.
