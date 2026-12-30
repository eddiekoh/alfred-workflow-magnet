# Magnet Alfred Workflow

Type `mag` then a position — `mag top left`, `mag right`, `mag max`, `mag center` — and the front window moves there via Magnet's Ctrl+Option shortcuts (sent with System Events; Alfred needs Accessibility permission).

Positions: left, right, top, bottom, top left, top right, bottom left, bottom right, left third, center third, right third, left two thirds, center two thirds, right two thirds, maximize, center, restore, reasonable size. Aliases: `tl`, `tr`, `bl`, `br`, `max`, `l3`, `c3`, `r3`, `l23`, `c23`, `r23`, `rs`.

**Reasonable size** (60% of the screen, at most 1025 x 900, centred) is not a Magnet shortcut: the workflow resizes the front window itself.

Note: `icon.png` and `icons/*.png` (position diagrams) are binary assets committed via normal git, not through the Muse connector.

## Development

`./dev.sh` builds `dist/<Name>.alfredworkflow` and opens it (Alfred asks to import/replace).
`./dev.sh --sync` copies the files into the already-installed workflow with no prompt (import it once first).
`./dev.sh --build` only builds the zip. Scripts in `scripts/` folders are made executable automatically.
