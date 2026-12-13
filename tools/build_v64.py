"""Add deep ocean wall placement attempts to the V63 rules."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.build_v57_dist import build_package
from tools.build_v59 import ROOT, write_json
from tools.build_v63 import build_pack as build_v63


TARGET = ROOT / 'experiments/balance-v64/behavior_pack'
VERSION = (0, 1, 17)
DIST = ROOT / 'data/package-archive/cave-diamonds-v0.1.17.mcpack'


def build_pack(target=TARGET):
    target = build_v63(target)
    rules = target / 'feature_rules'
    rule = json.loads((rules / 'ocean_cave_rule.json').read_text())
    body = rule['minecraft:feature_rules']
    body['description'] = {
        'identifier': 'cavediamonds:ocean_fissure_rule',
        'places_feature': 'cavediamonds:ocean_cave_wall',
    }
    body['distribution']['iterations'] = 2
    body['distribution']['y']['extent'] = [-52, 16]
    write_json(rules / 'ocean_fissure_rule.json', rule)

    manifest_path = target / 'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    manifest['header']['name'] = 'Cave Diamonds – V64 Ocean Fissures'
    manifest['header']['description'] = 'Zusätzliche Diamantfunde an tiefen Unterwasserwänden.'
    write_json(manifest_path, manifest)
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
