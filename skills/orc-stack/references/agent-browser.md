# agent-browser (Vercel Labs)

Source: https://github.com/vercel-labs/agent-browser. Commands below were checked against
`agent-browser --help` for version 0.45.

## Why this and not Playwright

It is a CLI built for agents: one shell command per action, a compact accessibility snapshot with refs
(`@e1`, `@e2`) instead of brittle selectors, and a daemon that keeps the browser open between commands.
No test project, no Node script to write. Do not switch to Playwright (library or MCP) unless the user
asks for it.

## Install

```bash
npm install -g agent-browser
agent-browser install            # downloads Chrome for Testing, first time only
# Linux with missing system libraries:
agent-browser install --with-deps
# Homebrew alternative: brew install agent-browser && agent-browser install
# No install at all: npx agent-browser open example.com
```

The CLI ships its own version-matched guide: `agent-browser skills get core` (add `--full` for every
command). Read it when you need a command not listed here. For flags: `agent-browser <command> --help`.

## Core loop

```bash
agent-browser open http://127.0.0.1:8000/
agent-browser snapshot -i                # interactive elements only, each with a ref
agent-browser click @e2                  # refs come from the latest snapshot
agent-browser fill @e3 "me@example.com"
agent-browser get text @e1
agent-browser screenshot page.png        # --full for the whole page
agent-browser close
```

Useful checks:

```bash
agent-browser is visible "#signup"       # prints true/false (also: enabled, checked)
agent-browser get box "#signup"          # x, y, width, height in CSS px
agent-browser set viewport 390 844       # also: set device "iPhone 14", set media dark
agent-browser find role button click     # semantic locators: role, text, label, placeholder, testid
agent-browser console                    # page console log
agent-browser errors                     # page errors
```

## Gotchas found in testing

- **Use a named session.** The daemon is shared: two agents (or two parallel tasks) on the default
  session will steal each other's browser and you get "Resource temporarily unavailable" or "Chrome
  launch task failed". Put `--session <name>` before the command, every time:
  `agent-browser --session check open URL`.
- **Open first, then set the viewport.** `set viewport` before any `open` can fail to auto-launch.
- **Selectors:** CSS (`#signup`, `button.primary`) and refs (`@e2`) work. Playwright-style
  `text=Sign up` does not, and returns `false` rather than an error. Use `snapshot -i` to get a ref,
  or `find text "Sign up" ...`.
- **"Visible" is not "on screen".** `is visible` is true for an element below the fold. If the task is
  "visible without scrolling", also compare `get box` y + height with the viewport height.
- **Local files:** serve them (`python3 -m http.server 8000` in the folder, run in the background) and
  open `http://127.0.0.1:8000/`; stop the server afterwards.
- **Check the screenshot.** A screenshot of a 404 or a blank page still "succeeds". Look at the image
  (Read it) or at least `get title` / `snapshot -i` to confirm the right page loaded.

## Responsive check recipe

`scripts/page_check.sh URL SELECTOR OUTDIR` runs this at 390x844, 768x1024 and 1440x900:

```bash
S="--session pagecheck"
agent-browser $S open "$URL"
for vp in "mobile 390 844" "tablet 768 1024" "desktop 1440 900"; do
  set -- $vp
  agent-browser $S set viewport $2 $3
  agent-browser $S is visible "$SEL"
  agent-browser $S get box "$SEL"
  agent-browser $S screenshot "$OUT/$1-$2.png"
done
agent-browser $S close
```

Report per width: visible true/false, box, in-viewport yes/no, screenshot path.
