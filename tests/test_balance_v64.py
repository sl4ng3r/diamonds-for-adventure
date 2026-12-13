import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools.build_v63 import build_pack as build_v63
from tools.build_v64 import DIST, VERSION, build_pack


class OceanFissureBalanceTest(unittest.TestCase):
    def test_dist_contains_only_the_current_package(self):
        self.assertEqual(sorted(DIST.parent.glob('*.mcpack')), [DIST])

    def test_dist_matches_the_current_generation_rules(self):
        with TemporaryDirectory() as directory, ZipFile(DIST) as archive:
            pack = build_pack(Path(directory) / 'pack')
            files = {p.relative_to(pack).as_posix(): p
                     for p in pack.rglob('*') if p.is_file() and p.name != 'manifest.json'}
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()), set(files) | {'manifest.json', 'pack_icon.png'})
            for name, path in files.items():
                self.assertEqual(archive.read(name), path.read_bytes(), name)
            manifest = json.loads(archive.read('manifest.json'))
            original = json.loads((pack / 'manifest.json').read_text())
            self.assertEqual(manifest['header']['uuid'], original['header']['uuid'])
            self.assertEqual(manifest['header']['version'], list(VERSION))
            self.assertEqual(manifest['dependencies'], original['dependencies'])
            self.assertEqual([m['version'] for m in manifest['modules']],
                             [list(VERSION)] * len(original['modules']))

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
