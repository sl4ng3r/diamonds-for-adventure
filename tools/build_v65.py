"""Extend ocean diamond anchors into three- or four-block veins."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.build_v57_dist import build_package
from tools.build_v59 import ROOT, SURFACES, write_feature, write_json
from tools.build_v64 import build_pack as build_v64


TARGET = ROOT / 'experiments/balance-v65/behavior_pack'
VERSION = (0, 1, 18)
DIST = ROOT / 'dist/cave-diamonds-v0.1.18.mcpack'
OFFSETS = {
    'east': (1, 0, 0), 'west': (-1, 0, 0),
    'north': (0, 0, -1), 'south': (0, 0, 1),
    'down': (0, -1, 0), 'up': (0, 1, 0),
}
EXPOSED = [
    'minecraft:air', 'minecraft:water', 'minecraft:flowing_water',
    'minecraft:lava', 'minecraft:flowing_lava',
]


def build_pack(target=TARGET):
    target = build_v64(target)
    for kind, host, ore in (
        ('stone', 'minecraft:stone', 'minecraft:diamond_ore'),
        ('deepslate', 'minecraft:deepslate', 'minecraft:deepslate_diamond_ore'),
    ):
        write_feature(target, f'ocean_vein_buried_{kind}', 'single_block_feature', {
            'places_block': ore,
            'may_replace': [host],
            'may_not_attach_to': {face: EXPOSED
                                  for face in ('top', 'bottom', 'north', 'south', 'east', 'west')},
            'enforce_placement_rules': False,
            'enforce_survivability_rules': False,
        })
    write_feature(target, 'ocean_vein_buried_select', 'aggregate_feature', {
        'features': ['cavediamonds:ocean_vein_buried_stone', 'cavediamonds:ocean_vein_buried_deepslate'],
        'early_out': 'first_success',
    })
    for direction, (x, y, z) in OFFSETS.items():
        # A ceiling vein can extend upward only below the ocean height cap.
        write_feature(target, f'ocean_vein_step_{direction}', 'scatter_feature', {
            'places_feature': 'cavediamonds:ocean_vein_buried_select',
            'distribution': {
                'iterations': 'return v.originy < 35 ? 1 : 0;' if y == 1 else 1,
                'x': x, 'y': y, 'z': z,
            },
        })
    write_feature(target, 'ocean_vein_next', 'aggregate_feature', {
        'features': [f'cavediamonds:ocean_vein_step_{name}' for name in OFFSETS],
        'early_out': 'first_success',
    })
    for size in (3, 4):
        write_feature(target, f'ocean_vein_{size}', 'sequence_feature', {
            'features': ['cavediamonds:cave_select'] + ['cavediamonds:ocean_vein_next'] * (size - 1),
        })
    write_feature(target, 'ocean_vein_choice', 'weighted_random_feature', {
        'features': [['cavediamonds:ocean_vein_3', 1], ['cavediamonds:ocean_vein_4', 1]],
    })
    for surface in SURFACES:
        path = target / 'features' / f'ocean_cave_{surface}.json'
        feature = json.loads(path.read_text())
        feature['minecraft:snap_to_surface_feature']['feature_to_snap'] = 'cavediamonds:ocean_vein_choice'
        write_json(path, feature)
    path = target / 'manifest.json'
    manifest = json.loads(path.read_text())
    manifest['header']['name'] = 'Cave Diamonds – V65 Ocean Veins'
    manifest['header']['description'] = 'Diamantadern mit Erz hinter der Unterwasserwand.'
    write_json(path, manifest)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', action='store_true', help=f'Build {DIST.name}')
    if parser.parse_args().package:
        with TemporaryDirectory() as directory:
            print(build_package(DIST, VERSION, source=build_pack(Path(directory) / 'behavior_pack')))
    else:
        print(build_pack())


if __name__ == '__main__':
    main()
