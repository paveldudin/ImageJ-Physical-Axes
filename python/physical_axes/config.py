"""Persist named configurations with locale-independent numbers. Python 3.6+."""
import json
import os

DEFAULT = {
    'default_optics': 'ZP1_high', 'default_plate': 'Standard',
    'optics': {
        'ZP1_high': {'st': -1.25, 'sz': 41.0, 'image': 'ZP1_high.png', 'caption': ''},
        'ZP2_middle': {'st': None, 'sz': None, 'image': 'ZP2_middle.png', 'caption': ''},
        'ZP3_low': {'st': None, 'sz': None, 'image': 'ZP3_low.png', 'caption': ''},
        'Capillary': {'st': None, 'sz': None, 'image': 'Capillary.png', 'caption': ''},
        'MacroMirror': {'st': None, 'sz': None, 'image': 'MacroMirror.png', 'caption': ''}},
    'plates': {
        'Standard': {'width': 11.0, 'height': 15.5, 'dz': 0.0, 'image': 'Standard.png', 'caption': ''},
        'In-operando': {'width': 12.0, 'height': 12.0, 'dz': 3.5, 'image': 'In-operando.png', 'caption': ''},
        'Square': {'width': 12.0, 'height': 12.0, 'dz': 0.0, 'image': 'Square.png', 'caption': ''}},
    'display': {'axis_thickness': 2.0, 'st_positive_right': True, 'sz_positive_up': True,
                'st_offset': 0.0, 'sz_offset': 0.0, 'skip_refinement': False},
    'rotation': {'st_mode': '13.4', 'st_manual': 13.4, 'st_refine': True, 'st_range': 1.0,
                 'sz_mode': '0', 'sz_manual': 0.0, 'sz_refine': True, 'sz_range': 1.0}
}

def load(path):
    if not os.path.exists(path):
        return json.loads(json.dumps(DEFAULT))
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)

def parse_number(value):
    return float(value.strip().replace(',', '.'))
