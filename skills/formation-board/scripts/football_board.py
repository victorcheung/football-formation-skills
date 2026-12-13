"""Shared renderer for the football formation skills.

The module deliberately uses only the Python standard library. It validates a
small JSON config and returns a standalone, self-contained HTML poster.
"""

from __future__ import annotations

import html
import re
from typing import Any


FORMATIONS: dict[str, list[tuple[int, int]]] = {
    "4-3-3": [
        (50, 93), (84, 74), (62, 76), (38, 76), (16, 74),
        (50, 58), (70, 54), (30, 54),
        (82, 28), (50, 24), (18, 28),
    ],
    "4-2-3-1": [
        (50, 93), (84, 76), (62, 78), (38, 78), (16, 76),
        (38, 60), (62, 60),
        (20, 40), (50, 42), (80, 40),
        (50, 24),
    ],
    "4-4-2": [
        (50, 93), (84, 76), (62, 78), (38, 78), (16, 76),
        (84, 52), (62, 54), (38, 54), (16, 52),
        (62, 28), (38, 28),
    ],
    "3-5-2": [
        (50, 93), (72, 78), (50, 80), (28, 78),
        (88, 54), (68, 56), (50, 60), (32, 56), (12, 54),
        (62, 28), (38, 28),
    ],
    "3-4-2-1": [
        (50, 93), (72, 78), (50, 80), (28, 78),
        (86, 56), (62, 58), (38, 58), (14, 56),
        (66, 38), (34, 38),
        (50, 24),
    ],
    "4-2-2-2": [
        (50, 93), (84, 76), (62, 78), (38, 78), (16, 76),
        (38, 60), (62, 60),
        (78, 42), (22, 42),
        (62, 26), (38, 26),
    ],
    "5-3-2": [
        (50, 93), (88, 70), (68, 78), (50, 80), (32, 78), (12, 70),
        (68, 54), (50, 58), (32, 54),
        (62, 28), (38, 28),
    ],
}

PATTERNS = {"solid", "vertical", "horizontal", "halves", "checker"}
HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def _esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _color(value: Any, fallback: str) -> str:
    text = str(value or "").strip()
    return text if HEX_RE.match(text) else fallback


def _is_light(color: str) -> bool:
    red = int(color[1:3], 16)
    green = int(color[3:5], 16)
    blue = int(color[5:7], 16)
    return (0.299 * red + 0.587 * green + 0.114 * blue) > 160


def _spec(raw: Any, default_primary: str) -> dict[str, str]:
    raw = raw if isinstance(raw, dict) else {}
    pattern = str(raw.get("pattern", "solid")).strip().lower()
    if pattern not in PATTERNS:
        pattern = "solid"

    primary = _color(raw.get("primary"), default_primary)
    secondary = _color(raw.get("secondary"), "#ffffff")
    light = _is_light(primary)

    return {
        "pattern": pattern,
        "primary": primary,
        "secondary": secondary,
        "number": _color(raw.get("number"), "#0f172a" if light else "#ffffff"),
        "outline": _color(raw.get("outline"), "#ffffff" if light else "#000000"),
        "line": _color(raw.get("line"), "#0f172a" if light else "#ffffff"),
    }


def _validate_team(raw: Any, label: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError(f"{label} must be an object")

    name = str(raw.get("name", "")).strip()
    if not name:
        raise ValueError(f"{label}.name is required")

    formation = str(raw.get("formation", "")).strip()
    if formation not in FORMATIONS:
        choices = ", ".join(FORMATIONS)
        raise ValueError(f"{label}.formation must be one of: {choices}")

    players = raw.get("players")
    if not isinstance(players, list) or len(players) != 11:
        raise ValueError(f"{label}.players must contain exactly 11 players")

    normalized_players: list[dict[str, Any]] = []
    for index, player in enumerate(players):
        if not isinstance(player, dict):
            raise ValueError(f"{label}.players[{index}] must be an object")
        if "number" not in player or "name" not in player:
            raise ValueError(f"{label}.players[{index}] needs number and name")
        player_name = str(player["name"]).strip()
        if not player_name:
            raise ValueError(f"{label}.players[{index}].name is empty")
        normalized_players.append(
            {"number": player["number"], "name": player_name}
        )

    result = dict(raw)
    result.update(
        {"name": name, "formation": formation, "players": normalized_players}
    )
    return result


def _pattern(pattern_id: str, spec: dict[str, str]) -> str:
    pattern = spec["pattern"]
    primary = spec["primary"]
    secondary = spec["secondary"]

    if pattern == "vertical":
        return (
            f'<pattern id="{pattern_id}" width="14" height="14" patternUnits="userSpaceOnUse">'
            f'<rect width="14" height="14" fill="{secondary}"></rect>'
            f'<rect width="7" height="14" fill="{primary}"></rect>'
            "</pattern>"
        )

    if pattern == "horizontal":
        return (
            f'<pattern id="{pattern_id}" width="14" height="14" patternUnits="userSpaceOnUse">'
            f'<rect width="14" height="14" fill="{primary}"></rect>'
            f'<rect width="14" height="7" fill="{secondary}"></rect>'
            "</pattern>"
        )

    if pattern == "halves":
        return (
            f'<pattern id="{pattern_id}" width="100" height="110" patternUnits="userSpaceOnUse">'
            f'<rect width="50" height="110" fill="{primary}"></rect>'
            f'<rect x="50" width="50" height="110" fill="{secondary}"></rect>'
            "</pattern>"
        )

    if pattern == "checker":
        return (
            f'<pattern id="{pattern_id}" width="20" height="20" patternUnits="userSpaceOnUse">'
            f'<rect width="20" height="20" fill="{primary}"></rect>'
            f'<rect width="10" height="10" fill="{secondary}"></rect>'
            f'<rect x="10" y="10" width="10" height="10" fill="{secondary}"></rect>'
            "</pattern>"
        )

    return (
        f'<pattern id="{pattern_id}" width="10" height="10" patternUnits="userSpaceOnUse">'
        f'<rect width="10" height="10" fill="{primary}"></rect>'
        "</pattern>"
    )


def _players_markup(
    team: dict[str, Any],
    positions: list[tuple[int, int]],
    prefix: str,
    spec: dict[str, str],
    gk_spec: dict[str, str],
) -> str:
    pieces: list[str] = []

    for index, player in enumerate(team["players"]):
        x, y = positions[index]
        is_goalkeeper = index == 0
        active = gk_spec if is_goalkeeper else spec
        kit_id = f"gk-{prefix}" if is_goalkeeper else f"kit-{prefix}"

        pieces.append(
            f'<div class="player" style="left:{x}%;top:{y}%;'
            f'--i:{index};--kit-number:{active["number"]};'
            f'--kit-outline:{active["outline"]};--kit-line:{active["line"]}">'
            f'<svg class="jersey" viewBox="0 0 100 110" aria-hidden="true">'
            f'<use href="#jersey-symbol" fill="url(#{kit_id})"></use>'
            f'<text class="jersey-number" x="50" y="70" text-anchor="middle" '
            f'dominant-baseline="middle">{_esc(player["number"])}</text>'
            "</svg>"
            f'<span class="name">{_esc(player["name"])}</span>'
            "</div>"
        )

    return "".join(pieces)


def _pitch(prefix: str, players_html: str, aria_label: str) -> str:
    top_clip = f"{prefix}-top-arc"
    bottom_clip = f"{prefix}-bottom-arc"

    return (
        '<div class="pitch-frame"><div class="pitch">'
        f'<svg class="pitch-svg" viewBox="0 0 680 1050" role="img" aria-label="{_esc(aria_label)}">'
        "<defs>"
        f'<clipPath id="{top_clip}"><rect x="0" y="185" width="680" height="300"></rect></clipPath>'
        f'<clipPath id="{bottom_clip}"><rect x="0" y="565" width="680" height="300"></rect></clipPath>'
        "</defs>"
        '<rect class="grass" width="680" height="1050"></rect>'
        '<g class="stripes">'
        '<rect y="105" width="680" height="105"></rect>'
        '<rect y="315" width="680" height="105"></rect>'
        '<rect y="525" width="680" height="105"></rect>'
        '<rect y="735" width="680" height="105"></rect>'
        '<rect y="945" width="680" height="105"></rect>'
        "</g>"
        '<g class="lines">'
        '<rect x="20" y="20" width="640" height="1010" rx="3"></rect>'
        '<line x1="20" y1="525" x2="660" y2="525"></line>'
        '<circle cx="340" cy="525" r="91.5"></circle>'
        '<circle class="spot" cx="340" cy="525" r="4"></circle>'
        '<rect x="138.4" y="20" width="403.2" height="165"></rect>'
        '<rect x="248.4" y="20" width="183.2" height="55"></rect>'
        '<rect x="138.4" y="865" width="403.2" height="165"></rect>'
        '<rect x="248.4" y="975" width="183.2" height="55"></rect>'
        f'<circle cx="340" cy="130" r="91.5" clip-path="url(#{top_clip})"></circle>'
        f'<circle cx="340" cy="920" r="91.5" clip-path="url(#{bottom_clip})"></circle>'
        '<circle class="spot" cx="340" cy="130" r="4"></circle>'
        '<circle class="spot" cx="340" cy="920" r="4"></circle>'
        '<rect class="goal" x="290" y="8" width="100" height="12"></rect>'
        '<rect class="goal" x="290" y="1030" width="100" height="12"></rect>'
        '<path d="M 20 30 Q 20 20 30 20"></path>'
        '<path d="M 650 20 Q 660 20 660 30"></path>'
        '<path d="M 20 1020 Q 20 1030 30 1030"></path>'
        '<path d="M 650 1030 Q 660 1030 660 1020"></path>'
        "</g></svg>"
        f'<div class="players">{players_html}</div>'
        "</div></div>"
    )


def _header(title: str, meta: str) -> str:
    meta_html = f'<p class="match-meta">{_esc(meta)}</p>' if meta else ""
    return (
        '<header class="poster-head">'
        f"<h1>{_esc(title)}</h1>"
        f"{meta_html}"
        "</header>"
    )


def _defs(patterns: str) -> str:
    return (
        '<svg width="0" height="0" aria-hidden="true" focusable="false"><defs>'
        '<g id="jersey-symbol">'
        '<path d="M36 9 C30 10 25 12 21 15 L7 27 C5 29 5 33 7 35 L15 43 '
        'C17 45 20 45 22 43 L27 38 L24 101 C33 104 42 105 50 105 '
        'C58 105 67 104 76 101 L73 38 L78 43 C80 45 83 45 85 43 '
        'L93 35 C95 33 95 29 93 27 L79 15 C75 12 70 10 64 9 '
        'C60 17 55 20 50 20 C45 20 40 17 36 9 Z"></path>'
        '<path d="M36 9 C40 17 45 20 50 20 C55 20 60 17 64 9" '
        'fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" opacity=".85"></path>'
        '<path d="M27 38 L24 101 M73 38 L76 101" fill="none" '
        'stroke="currentColor" stroke-width="1.4" stroke-linecap="round" '
        'opacity=".22"></path>'
        "</g>"
        f"{patterns}"
        "</defs></svg>"
    )


def _shell(title: str, body: str, mode: str, patterns: str) -> str:
    return (
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{_esc(title)}</title>\n"
        f"<style>{CSS}</style>\n"
        "</head>\n"
        f'<body class="mode-{mode}">\n'
        f"{_defs(patterns)}\n"
        f"{body}\n"
        "</body>\n</html>\n"
    )


def render_single(config: dict[str, Any]) -> str:
    if not isinstance(config, dict):
        raise ValueError("config must be an object")

    team = _validate_team(config.get("team"), "team")
    title = str(config.get("title") or team["name"]).strip() or team["name"]
    meta = str(config.get("meta") or "").strip()

    spec = _spec(team.get("kit"), "#2f6fed")
    gk_spec = _spec(team.get("goalkeeper"), "#d7f45a")
    patterns = _pattern("kit-team", spec) + _pattern("gk-team", gk_spec)
    players_html = _players_markup(
        team, FORMATIONS[team["formation"]], "team", spec, gk_spec
    )

    body = (
        '<div class="shell">'
        f"{_header(title, meta)}"
        '<main class="single-wrap">'
        '<div class="single-head">'
        f'<h2>{_esc(team["name"])}</h2>'
        f'<span class="chip">{_esc(team["formation"])}</span>'
        "</div>"
        f'{_pitch("team", players_html, team["name"] + " " + team["formation"] + " formation")}'
        "</main></div>"
    )
    return _shell(title, body, "single", patterns)


def render_match(config: dict[str, Any]) -> str:
    if not isinstance(config, dict):
        raise ValueError("config must be an object")

    home = _validate_team(config.get("home"), "home")
    away = _validate_team(config.get("away"), "away")
    title = (
        str(config.get("title") or f"{home['name']} vs {away['name']}").strip()
        or f"{home['name']} vs {away['name']}"
    )
    meta = str(config.get("meta") or "").strip()

    home_spec = _spec(home.get("kit"), "#2f6fed")
    away_spec = _spec(away.get("kit"), "#7a1f2b")
    home_gk = _spec(home.get("goalkeeper"), "#d7f45a")
    away_gk = _spec(away.get("goalkeeper"), "#f5c400")

    patterns = "".join(
        [
            _pattern("kit-home", home_spec),
            _pattern("gk-home", home_gk),
            _pattern("kit-away", away_spec),
            _pattern("gk-away", away_gk),
        ]
    )

    home_players = _players_markup(
        home, FORMATIONS[home["formation"]], "home", home_spec, home_gk
    )
    away_players = _players_markup(
        away, FORMATIONS[away["formation"]], "away", away_spec, away_gk
    )

    home_panel = (
        f'<section class="team-panel home" style="--team-accent:{home_spec["primary"]}">'
        '<div class="team-head">'
        '<div><p class="side-label">Home</p>'
        f'<h2>{_esc(home["name"])}</h2></div>'
        f'<span class="chip">{_esc(home["formation"])}</span>'
        "</div>"
        f'{_pitch("home", home_players, home["name"] + " " + home["formation"] + " formation")}'
        "</section>"
    )

    away_panel = (
        f'<section class="team-panel away" style="--team-accent:{away_spec["primary"]}">'
        '<div class="team-head">'
        '<div><p class="side-label">Away</p>'
        f'<h2>{_esc(away["name"])}</h2></div>'
        f'<span class="chip">{_esc(away["formation"])}</span>'
        "</div>"
        f'{_pitch("away", away_players, away["name"] + " " + away["formation"] + " formation")}'
        "</section>"
    )

    body = (
        '<div class="shell">'
        f"{_header(title, meta)}"
        f'<main class="match-grid">{home_panel}{away_panel}</main>'
        "</div>"
    )
    return _shell(title, body, "match", patterns)


CSS = """
:root {
  color-scheme: dark;
  --bg: #07110d;
  --panel: #0c1914;
  --ink: #f3f7f2;
  --muted: #92a89b;
  --line: rgba(255, 255, 255, 0.14);
  --accent: #c9f24b;
  --accent-ink: #101806;
  --pitch-1: #0e4d31;
  --pitch-2: #115b39;
  --pitch-line: rgba(255, 255, 255, 0.55);
  --font-display: "Barlow Condensed", "Arial Narrow", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", system-ui, -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-body);
  -webkit-font-smoothing: antialiased;
}

body.mode-single {
  background:
    radial-gradient(circle at 50% 8%, rgba(201, 242, 75, 0.07), transparent 30%),
    radial-gradient(circle at 50% 38%, rgba(0, 104, 168, 0.13), transparent 46%),
    var(--bg);
}

body.mode-match {
  background:
    radial-gradient(circle at 18% 8%, rgba(45, 105, 255, 0.11), transparent 32%),
    radial-gradient(circle at 82% 8%, rgba(142, 47, 60, 0.12), transparent 32%),
    var(--bg);
}

.shell {
  max-width: 1180px;
  margin: 0 auto;
  padding-left: max(16px, env(safe-area-inset-left, 0px));
  padding-right: max(16px, env(safe-area-inset-right, 0px));
  padding-block: 26px 38px;
}

.mode-single .shell { max-width: 980px; }

.poster-head {
  text-align: center;
  padding-block: 0 18px;
  border-bottom: 1px solid var(--line);
}

h1 {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(40px, 5.2vw, 64px);
  font-weight: 600;
  line-height: 0.95;
  letter-spacing: 0.01em;
  text-wrap: balance;
}

.match-meta {
  margin: 9px 0 0;
  color: var(--muted);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.08em;
  line-height: 1.5;
  text-transform: uppercase;
  font-variant-numeric: tabular-nums;
  text-wrap: balance;
}

.single-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px;
  max-width: 820px;
  margin: 22px auto 12px;
}

.single-head h2 {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(27px, 2.6vw, 36px);
  font-weight: 600;
  line-height: 1;
  letter-spacing: 0.04em;
}

.match-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  align-items: start;
  margin-top: 22px;
}

.team-panel {
  min-width: 0;
  padding: 16px;
  border: 1px solid var(--line);
  border-top: 3px solid var(--team-accent);
  border-radius: 14px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.035), transparent 30%), var(--panel);
}

.team-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 10px;
}

.side-label {
  margin: 0;
  color: var(--muted);
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.18em;
  text-transform: uppercase;
}

.team-head h2 {
  margin: 2px 0 0;
  font-family: var(--font-display);
  font-size: clamp(27px, 2.6vw, 36px);
  font-weight: 600;
  line-height: 1;
  letter-spacing: 0.04em;
}

.chip {
  flex: 0 0 auto;
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--accent);
  color: var(--accent-ink);
  font-family: var(--font-display);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.pitch-frame {
  width: 100%;
  margin-inline: auto;
  aspect-ratio: 68 / 105;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 9px;
  background: var(--pitch-1);
  box-shadow: 0 22px 60px rgba(0, 0, 0, 0.46);
}

.mode-single .pitch-frame { max-width: 820px; }
.mode-match .pitch-frame { max-width: 520px; }

.pitch {
  position: relative;
  width: 100%;
  height: 100%;
  background: var(--pitch-1);
}

.mode-single .pitch { --token: clamp(46px, 6.4vw, 84px); }
.mode-match .pitch { --token: clamp(40px, 4vw, 56px); }

.pitch::after {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  box-shadow: inset 0 0 100px rgba(0, 0, 0, 0.46);
  background: radial-gradient(ellipse at 50% 16%, rgba(255, 255, 255, 0.06), transparent 58%);
}

.pitch-svg { display: block; width: 100%; height: 100%; }
.pitch-svg .grass { fill: var(--pitch-1); }
.pitch-svg .stripes rect { fill: var(--pitch-2); }
.pitch-svg .lines {
  fill: none;
  stroke: var(--pitch-line);
  stroke-width: 3;
  stroke-linecap: round;
}
.pitch-svg .spot { fill: var(--pitch-line); stroke: none; }
.pitch-svg .goal { stroke-width: 2.5; }

.players { position: absolute; inset: 0; z-index: 2; }

.player {
  position: absolute;
  left: 50%;
  top: 50%;
  width: var(--token);
  height: calc(var(--token) * 1.1);
  transform: translate(-50%, -50%);
  animation: player-in 0.5s both;
  animation-delay: calc(var(--i, 0) * 35ms);
}

@keyframes player-in {
  from { opacity: 0; transform: translate(-50%, -46%) scale(0.94); }
  to { opacity: 1; transform: translate(-50%, -50%) scale(1); }
}

.jersey {
  display: block;
  width: 100%;
  height: 100%;
  color: var(--kit-line, #ffffff);
  filter: drop-shadow(0 4px 7px rgba(0, 0, 0, 0.4));
  transition: transform 0.18s ease;
}

.player:hover .jersey { transform: scale(1.08); }

.jersey-number {
  font-family: var(--font-display);
  font-size: 42px;
  font-weight: 700;
  fill: var(--kit-number, #ffffff);
  stroke: var(--kit-outline, #000000);
  stroke-width: 2.6;
  stroke-linejoin: round;
  paint-order: stroke;
}

.name {
  position: absolute;
  left: 50%;
  bottom: calc(100% + 4px);
  transform: translateX(-50%);
  padding: 2px 6px;
  border-radius: 3px;
  background: rgba(4, 10, 7, 0.72);
  color: #ffffff;
  font-family: var(--font-display);
  font-size: clamp(11px, 1vw, 15px);
  font-weight: 600;
  letter-spacing: 0.04em;
  white-space: nowrap;
  text-shadow: 0 1px 4px rgba(0, 0, 0, 0.95);
  text-transform: uppercase;
}

.mode-single .name { font-size: clamp(12px, 1.4vw, 20px); }

@media (max-width: 900px) {
  .match-grid { grid-template-columns: 1fr; }
  .mode-match .pitch-frame { max-width: 560px; }
}

@media (max-width: 520px) {
  .shell { padding-block: 20px 28px; }
  .match-meta { font-size: 10.5px; letter-spacing: 0.05em; }
  .team-panel { padding: 12px; }
  .mode-match .pitch-frame { max-width: 100%; }
  .mode-single .pitch-frame { max-width: 100%; }
  .single-head { margin-top: 18px; }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
"""
