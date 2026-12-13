import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.build_v63 import build_pack as build_v63
from tools.build_v64 import build_pack


class OceanFissureBalanceTest(unittest.TestCase):
    def test_deep_bonus_uses_the_water_wall_feature_only_in_oceans(self):
        with TemporaryDirectory() as directory:
            old = build_v63(Path(directory) / 'old')
            new = build_pack(Path(directory) / 'new')
            added_rule = Path('feature_rules/ocean_fissure_rule.json')
            sources = {p.relative_to(old) for p in old.rglob('*') if p.is_file()}
            self.assertEqual({p.relative_to(new) for p in new.rglob('*') if p.is_file()},
                             sources | {added_rule})
            for path in sources - {Path('manifest.json')}:
                self.assertEqual((old / path).read_bytes(), (new / path).read_bytes(), path)

            rule = json.loads((new / added_rule).read_text())['minecraft:feature_rules']
            self.assertEqual(rule['description']['places_feature'], 'cavediamonds:ocean_cave_wall')
            self.assertEqual(rule['conditions']['minecraft:biome_filter'],
                             {'test': 'has_biome_tag', 'value': 'ocean'})
            self.assertEqual(rule['distribution']['iterations'], 2)
            self.assertEqual(rule['distribution']['y']['extent'], [-52, 16])
