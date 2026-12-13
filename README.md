# Football Formation Skills

Two small agent skills for clean football formation graphics. Both render a
standalone HTML poster with short-sleeve shirt icons, back numbers, player names,
and configurable kit colors/patterns.

| Skill | Output |
|---|---|
| [`formation-board`](skills/formation-board/SKILL.md) | One team, one formation |
| [`match-lineup-board`](skills/match-lineup-board/SKILL.md) | HOME left, AWAY right, two formations |

## Previews

**Match lineup board**

![Inter vs Torino match lineup board](docs/match-board.png)

**Single-team formation board**

![Inter Milan formation board](docs/single-board.png)

## Quick start

```bash
git clone https://github.com/victorcheung/football-formation-skills.git
cd football-formation-skills

python skills/formation-board/scripts/build_board.py \
  skills/formation-board/examples/inter-352.json \
  out/single.html

python skills/match-lineup-board/scripts/build_match_board.py \
  skills/match-lineup-board/examples/inter-torino.json \
  out/match.html
```

Open the generated HTML in a browser. For a PNG, take a full-page screenshot
with a browser, Playwright, or any headless browser.

## What each skill does

### `formation-board`

One team, 11 players, one formation. The poster contains the title, optional
meta line, a team/formation label, and the pitch. No report text.

```json
{
  "title": "INTER MILAN",
  "meta": "",
  "team": {
    "name": "INTER",
    "formation": "3-5-2",
    "kit": { "pattern": "vertical", "primary": "#0068a8", "secondary": "#111111" },
    "goalkeeper": { "pattern": "solid", "primary": "#d7f45a" },
    "players": [
      { "number": 1, "name": "J. MARTINEZ" }
    ]
  }
}
```

`players` must contain exactly 11 entries.

### `match-lineup-board`

Two teams, HOME on the left and AWAY on the right. Each team has its own
formation, kit, goalkeeper kit, and XI.

```json
{
  "title": "INTER vs TORINO",
  "meta": "SAN SIRO · MILAN · 13 DEC 2026 · 15:00 CET / 22:00 UTC+8"
}
```

Each side takes `name`, `formation`, `kit`, `goalkeeper`, and a `players` array
of exactly 11 entries. See `skills/match-lineup-board/examples/inter-torino.json`
for a complete file.

## Supported formations

`4-3-3`, `4-2-3-1`, `4-4-2`, `3-5-2`, `3-4-2-1`, `4-2-2-2`, `5-3-2`.

## Kit options

| Field | Values |
|---|---|
| `pattern` | `solid`, `vertical`, `horizontal`, `halves`, `checker` |
| `primary` | `#RRGGBB` |
| `secondary` | `#RRGGBB` |
| `number` | optional contrast color for the back number |
| `outline` | optional outline color for the back number |
| `line` | optional collar/seam color |

If `number`, `outline`, or `line` are omitted, the renderer picks a readable
contrast color from `primary`.

## Install as an agent skill

Copy the skill directory into the skills directory used by your host:

```text
# Claude Code
~/.claude/skills/formation-board
~/.claude/skills/match-lineup-board

# WorkBuddy / CodeBuddy
~/.codebuddy/skills/formation-board
~/.codebuddy/skills/match-lineup-board
```

Or keep the repository cloned and point the agent at the relevant
`SKILL.md` and `scripts/` directory.

## Development

```bash
python -m unittest discover -s tests -v
```

The renderer uses only the Python standard library. The HTML links Google Fonts
for Barlow Condensed and Inter; if the network is unavailable it falls back to
system fonts.

## Scope and accuracy

- The skills visualize lineups; they do not fetch, predict, or invent them.
  Use confirmed lineups or clearly identified predicted XIs.
- No club crests, sponsor marks, or league logos are included. Kits are color
  and pattern approximations.
- The output is intentionally clean. Put venue/date/kick-off in `meta`; leave it
  empty when the user wants only the pitch.

## License

MIT. See [LICENSE](LICENSE).
