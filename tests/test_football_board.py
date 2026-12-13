from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "formation-board" / "scripts"))

from football_board import FORMATIONS, render_match, render_single  # noqa: E402


def players(names: list[str]) -> list[dict[str, object]]:
    return [
        {"number": index + 1, "name": name}
        for index, name in enumerate(names)
    ]


class FormationTests(unittest.TestCase):
    def test_every_formation_has_eleven_unique_positions(self) -> None:
        for name, positions in FORMATIONS.items():
            with self.subTest(formation=name):
                self.assertEqual(len(positions), 11)
                self.assertEqual(len(set(positions)), 11)
                for x, y in positions:
                    self.assertGreaterEqual(x, 0)
                    self.assertLessEqual(x, 100)
                    self.assertGreaterEqual(y, 0)
                    self.assertLessEqual(y, 100)


class RenderTests(unittest.TestCase):
    def test_single_board_contains_team_players_and_kits(self) -> None:
        config = {
            "title": "INTER MILAN",
            "team": {
                "name": "INTER",
                "formation": "3-5-2",
                "kit": {
                    "pattern": "vertical",
                    "primary": "#0068a8",
                    "secondary": "#111111",
                },
                "players": players([f"PLAYER {i}" for i in range(1, 12)]),
            },
        }

        document = render_single(config)

        self.assertIn("<title>INTER MILAN</title>", document)
        self.assertIn("PLAYER 1", document)
        self.assertIn("PLAYER 11", document)
        self.assertIn('id="kit-team"', document)
        self.assertIn('id="gk-team"', document)
        self.assertIn("3-5-2", document)
        self.assertNotIn("None", document)

    def test_match_board_contains_home_and_away(self) -> None:
        config = {
            "title": "INTER vs TORINO",
            "meta": "SAN SIRO · 13 DEC 2026",
            "home": {
                "name": "INTER",
                "formation": "3-5-2",
                "players": players([f"HOME {i}" for i in range(1, 12)]),
            },
            "away": {
                "name": "TORINO",
                "formation": "3-5-2",
                "kit": {"pattern": "solid", "primary": "#7a1f2b"},
                "players": players([f"AWAY {i}" for i in range(1, 12)]),
            },
        }

        document = render_match(config)

        self.assertIn("INTER vs TORINO", document)
        self.assertIn("HOME", document)
        self.assertIn("AWAY", document)
        self.assertIn("HOME 1", document)
        self.assertIn("AWAY 11", document)
        self.assertIn('id="kit-home"', document)
        self.assertIn('id="kit-away"', document)
        self.assertIn("SAN SIRO", document)

    def test_player_count_is_validated(self) -> None:
        config = {
            "team": {
                "name": "INTER",
                "formation": "3-5-2",
                "players": [{"number": 1, "name": "ONLY ONE"}],
            }
        }
        with self.assertRaises(ValueError):
            render_single(config)

    def test_unknown_formation_is_rejected(self) -> None:
        config = {
            "team": {
                "name": "INTER",
                "formation": "9-9-9",
                "players": players([f"P{i}" for i in range(1, 12)]),
            }
        }
        with self.assertRaises(ValueError):
            render_single(config)

    def test_player_names_are_escaped(self) -> None:
        config = {
            "team": {
                "name": "INTER",
                "formation": "4-3-3",
                "players": players(["<script>alert(1)</script>"] + [f"P{i}" for i in range(2, 12)]),
            }
        }
        document = render_single(config)
        self.assertNotIn("<script>alert(1)</script>", document)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", document)


if __name__ == "__main__":
    unittest.main()
