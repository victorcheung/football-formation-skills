---
name: formation-board
description: Use when the user wants a clean single-team football formation diagram — 4-3-3, 4-2-3-1, 4-4-2, 3-5-2, 3-4-2-1, 4-2-2-2, or 5-3-2 — with short-sleeve shirt icons, back numbers, and player names. Triggers include 画阵型图, 单队阵型, 首发阵型图, 足球阵型, formation diagram, lineup graphic.
version: 0.1.0
author: feibo
---

# Formation Board

Render one team's starting XI as a clean, standalone football formation poster.
The output contains only the title, optional match meta, the team/formation label,
and the pitch with shirt icons, numbers, and player names.

## When to use

- The user asks for a single team's formation, lineup, or starting XI.
- The user wants a clean image with no commentary, tables, or match report.
- The user supplies (or confirms) the XI and wants it visualized.

For a match with two teams, use the `match-lineup-board` skill instead.

## Input

The script takes one JSON file. Exactly 11 players are required.

```json
{
  "title": "INTER MILAN",
  "meta": "",
  "team": {
    "name": "INTER",
    "formation": "3-5-2",
    "kit": {
      "pattern": "vertical",
      "primary": "#0068a8",
      "secondary": "#111111"
    },
    "goalkeeper": {
      "pattern": "solid",
      "primary": "#d7f45a",
      "secondary": "#d7f45a"
    },
    "players": [
      { "number": 1, "name": "J. MARTINEZ" },
      { "number": 28, "name": "PAVARD" },
      { "number": 6, "name": "STONES" },
      { "number": 25, "name": "AKANJI" },
      { "number": 17, "name": "DIOUF" },
      { "number": 23, "name": "BARELLA" },
      { "number": 5, "name": "STANKOVIC" },
      { "number": 8, "name": "SUCIC" },
      { "number": 32, "name": "DIMARCO" },
      { "number": 94, "name": "ESPOSITO" },
      { "number": 10, "name": "LAUTARO" }
    ]
  }
}
```

### Formations

`4-3-3`, `4-2-3-1`, `4-4-2`, `3-5-2`, `3-4-2-1`, `4-2-2-2`, `5-3-2`.

### Kits

`kit.pattern` is `solid`, `vertical`, `horizontal`, `halves`, or `checker`.
`primary` and `secondary` are `#RRGGBB` colors. If `number`, `outline`, or
`line` are omitted, the renderer picks a readable contrast color.

The goalkeeper uses `goalkeeper` when supplied; otherwise it falls back to a
lime kit. Use a distinct goalkeeper color from both teams in a match.

## Run

From the skill directory:

```bash
python "${CODEBUDDY_SKILL_DIR}/scripts/build_board.py" input.json output.html
```

If running from a cloned repository:

```bash
python skills/formation-board/scripts/build_board.py \
  skills/formation-board/examples/inter-352.json \
  out/single.html
```

Open the HTML in a browser. To produce a PNG, take a full-page screenshot with
the browser tooling available in the host, or use any headless browser.

## Rules

- Do not invent players, numbers, formations, or kit colors. Use the user's
  confirmed lineup or a clearly identified predicted XI.
- Keep the poster clean: no scouting notes, tables, sources, or commentary
  unless the user explicitly asks for them.
- No club crests, sponsor marks, or league logos. Colors and patterns only.
- Player names are rendered uppercase by CSS, so `J. MARTINEZ` and
  `j. martinez` both read as `J. MARTINEZ`.
- If the user asks for Chinese match text, put it in `title` or `meta`; the
  renderer does not translate anything.

## Example

`examples/inter-352.json` renders a 3-5-2 Inter board with blue/black stripes and
a lime goalkeeper.
