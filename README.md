# Magnet Alfred Workflow

Type `mag` then a position — `mag top left`, `mag right`, `mag max`, `mag center` — and the front window moves there via Magnet's Ctrl+Option shortcuts (sent with System Events; Alfred needs Accessibility permission).

Positions: left, right, top, bottom, top left, top right, bottom left, bottom right, left third, center third, right third, left two thirds, center two thirds, right two thirds, maximize, center, restore. Aliases: `tl`, `tr`, `bl`, `br`, `max`, `l3`, `c3`, `r3`, `l23`, `c23`, `r23`.

## Custom sizes

1. In Magnet's settings, add a custom command with the size you want and give it a shortcut.
2. In Alfred, open this workflow's **Configure Workflow** and enter a name and the same shortcut, such as `ctrl+opt+s` (up to 5).
3. Type `mag` followed by the name.

Note: `icon.png` and `icons/*.png` (position diagrams) are binary assets committed via normal git, not through the Muse connector.

## Development

`./dev.sh` builds `dist/<Name>.alfredworkflow` and opens it (Alfred asks to import/replace).
`./dev.sh --sync` copies the files into the already-installed workflow with no prompt (import it once first).
`./dev.sh --build` only builds the zip. Scripts in `scripts/` folders are made executable automatically.
