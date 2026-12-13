# UI design review (anti "AI slop")

Sources (credit them when you use their checklists):
- unslop skill by Damir Sokolovsky, https://github.com/heydamir/unslop (CC BY 4.0).
- jakubkrehel/skills, https://github.com/jakubkrehel/skills (interfaces.dev), the `better-*` review
  skills (typography, layout, motion and similar). Check the repo for the current list.

If either skill is installed (look in `~/.claude/skills/` or the plugin list), run it. If not, use
their ideas as a checklist and say they were not installed.

## Steps

1. **Screenshots first, at several widths**, with agent-browser (see `agent-browser.md`):
   390x844 (mobile), 768x1024 (tablet), 1440x900 (desktop), plus `--full` once on desktop.
   `scripts/page_check.sh URL "<primary CTA selector>" shots/` does all three.
2. **Look for generic AI-made patterns**: purple-to-blue gradients by default, glassmorphism cards
   everywhere, emoji as icons, three identical feature cards, vague hero copy ("Unlock the power of"),
   centred everything, uniform rounded-2xl, fake testimonials, inconsistent spacing scale.
3. **Check the basics**: one clear primary action per screen, type scale and line length, contrast
   (WCAG AA), tap targets >= 44 px on mobile, nothing overflowing at 390 px.
4. **Attention check if the user supplies a gaze heatmap.** Tools such as Orion Redesign (Paradigm
   Machines) predict where eyes land; it predicts gaze, not clicks, and has no API, so the user exports
   the heatmap image. An open model such as UIGaze can also produce one. Overlay or compare: the primary
   action should sit in or next to a hot zone. If it does not, say where attention goes instead.
   Without a heatmap, do not invent one; reason from size, contrast and position.
5. **Report**: findings ordered by impact, each with the screenshot it is visible in and a concrete
   fix (CSS property, copy change, layout change).
