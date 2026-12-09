"""Persist Physical Axes named presets as editable XML. Python 3.6+."""
import json
import os
from xml.etree import ElementTree as ET
from xml.dom import minidom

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

def _encode(parent, value):
    if isinstance(value, dict):
        for name, child in value.items():
            _encode(ET.SubElement(parent, 'item', {'name': name}), child)
    else:
        if value is None:
            parent.set('type', 'null')
        elif isinstance(value, bool):
            parent.set('type', 'bool')
            parent.text = 'true' if value else 'false'
        elif isinstance(value, (int, float)):
            parent.set('type', 'number')
            parent.text = str(value)
        else:
            parent.set('type', 'string')
            parent.text = str(value)

def _decode(element):
    children = element.findall('item')
    if children:
        return {child.attrib['name']: _decode(child) for child in children}
    kind = element.attrib.get('type', 'string')
    value = element.text or ''
    if kind == 'null':
        return None
    if kind == 'bool':
        return value.strip().lower() == 'true'
    if kind == 'number':
        number = float(value)
        return int(number) if number.is_integer() else number
    return value

def load(path):
    if not os.path.exists(path):
        old = os.path.splitext(path)[0] + '.json'
        if os.path.exists(old):
            with open(old, 'r', encoding='utf-8') as f:
                cfg = json.load(f)
            save(path, cfg)
            return cfg
        return json.loads(json.dumps(DEFAULT))
    root = ET.parse(path).getroot()
    if root.tag != 'physical_axes' or root.attrib.get('version') != '2.2':
        raise ValueError('Unsupported Physical Axes XML configuration')
    data = _decode(root)
    for name in ('optics', 'plates', 'display', 'rotation', 'default_optics', 'default_plate'):
        if name not in data:
            raise ValueError('XML configuration missing ' + name)
    return data

def save(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    root = ET.Element('physical_axes', {'version': '2.2'})
    _encode(root, data)
    encoded = minidom.parseString(ET.tostring(root, encoding='utf-8')).toprettyxml(
        indent='  ', encoding='utf-8')
    temporary = path + '.tmp'
    with open(temporary, 'wb') as f:
        f.write(encoded)
    os.replace(temporary, path)

def parse_number(value):
    return float(value.strip().replace(',', '.'))
