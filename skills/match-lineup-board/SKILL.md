---
name: match-lineup-board
description: Use when the user wants a two-team football match lineup board with HOME on the left and AWAY on the right, each team in its own formation, with shirt icons, back numbers, and player names. Triggers include 比赛对阵图, 双方阵型图, 首发对阵, home away formation, match lineup board.
version: 0.1.0
author: feibo
---

# Match Lineup Board

Render a match as two vertical formation panels: HOME on the left and AWAY on
the right. Each side has its own formation, kit, goalkeeper kit, and XI. The
output contains only the match title, optional meta line, the two team labels,
and the two pitches.

## When to use

- The user names a specific fixture and wants both teams' lineups.
- The user says "home / away", "双方阵型", "对阵列", or "match lineup".
- The user wants a clean pre-match or post-match graphic, not a report.

For one team only, use the `formation-board` skill instead.

## Input

Exactly 11 players per team are required.

```json
{
  "title": "INTER vs TORINO",
  "meta": "SAN SIRO · MILAN · 13 DEC 2026 · 15:00 CET / 22:00 UTC+8",
  "home": {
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
  },
  "away": {
    "name": "TORINO",
    "formation": "3-5-2",
    "kit": {
      "pattern": "solid",
      "primary": "#7a1f2b",
      "secondary": "#ffffff"
    },
    "goalkeeper": {
      "pattern": "solid",
      "primary": "#f5c400",
      "secondary": "#f5c400"
    },
    "players": [
      { "number": 20, "name": "PERRI" },
      { "number": 23, "name": "COCO" },
      { "number": 44, "name": "ISMAJLI" },
      { "number": 15, "name": "COMUZZO" },
      { "number": 2, "name": "PATTERSON" },
      { "number": 10, "name": "VLASIC" },
      { "number": 8, "name": "MANDRAGORA" },
      { "number": 22, "name": "CASADEI" },
      { "number": 66, "name": "GINEITIS" },
      { "number": 19, "name": "ADAMS" },
      { "number": 91, "name": "ZAPATA" }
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

Each team's goalkeeper should be visually distinct from both outfield kits.
When omitted, the home goalkeeper defaults to lime and the away goalkeeper to
yellow.

## Run

From the skill directory:

```bash
python "${CODEBUDDY_SKILL_DIR}/scripts/build_match_board.py" input.json output.html
```

If running from a cloned repository:

```bash
python skills/match-lineup-board/scripts/build_match_board.py \
  skills/match-lineup-board/examples/inter-torino.json \
  out/match.html
```

Open the HTML in a browser. To produce a PNG, take a full-page screenshot with
the browser tooling available in the host, or use any headless browser.

## Rules

- Use home/away as the user states them. Do not silently swap sides.
- Do not invent lineups, numbers, formations, or kit colors. Use confirmed
  data or a clearly identified predicted XI.
- Keep the poster clean: no preview disclaimers, injury lists, sources, or
  commentary unless the user explicitly asks for them.
- No club crests, sponsor marks, or league logos. Colors and patterns only.
- `meta` is free text: venue, date, kick-off, competition. It is rendered under
  the title exactly as supplied.

## Example

`examples/inter-torino.json` renders Inter (home, 3-5-2, blue/black stripes) vs
Torino (away, 3-5-2, maroon), with a venue/date/kick-off meta line.
