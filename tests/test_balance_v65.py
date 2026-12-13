import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools.build_v64 import build_pack as build_v64
from tools.build_v65 import DIST, VERSION, build_pack


class OceanVeinTest(unittest.TestCase):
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

    def test_ocean_veins_target_three_or_four_and_preserve_dry_rules(self):
        with TemporaryDirectory() as directory:
            old = build_v64(Path(directory) / 'old')
            new = build_pack(Path(directory) / 'new')
            changed = {path.relative_to(old).as_posix()
                       for path in old.rglob('*') if path.is_file()
                       and path.read_bytes() != (new / path.relative_to(old)).read_bytes()}
            self.assertEqual(changed, {'manifest.json'} | {
                f'features/ocean_cave_{surface}.json' for surface in ('floor', 'ceiling', 'wall')
            })
            for surface in ('floor', 'ceiling', 'wall'):
                data = json.loads((new / f'features/ocean_cave_{surface}.json').read_text())
                self.assertEqual(data['minecraft:snap_to_surface_feature']['feature_to_snap'],
                                 'cavediamonds:ocean_vein_choice')
            for size in (3, 4):
                feature = json.loads((new / f'features/ocean_vein_{size}.json').read_text())
                sequence = feature['minecraft:sequence_feature']['features']
                self.assertEqual(sequence[0], 'cavediamonds:cave_select')
                self.assertEqual(len(sequence), size)
