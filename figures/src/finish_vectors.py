"""Finish two existing Wolfram exports without displaying them.

Input is the original committed vector output at ceb1e2d8. Use those exact
exports for replay. Fail on upstream geometry changes instead of guessing.
"""
from pathlib import Path
import xml.etree.ElementTree as ET

base = Path(__file__).resolve().parents[1] / 'generated'
for name, changes in {
    'F3_2_np_verifier': [('#gyph1-13', '#glyph1-13')],
    'F2_1_translator_solver': [
        ('L 259.699219 100.71875 "/>', 'L 232.699219 100.71875 "/>'),
        ('d="M 257.574219 94.667969', 'transform="translate(-27 0)" d="M 257.574219 94.667969'),
        ('L 497.109375 100.71875 "/>', 'L 489.109375 100.71875 "/>'),
        ('d="M 494.984375 94.667969', 'transform="translate(-8 0)" d="M 494.984375 94.667969'),
        ('L 741.710938 100.71875 "/>', 'L 757.710938 100.71875 "/>'),
        ('d="M 739.589844 94.667969', 'transform="translate(16 0)" d="M 739.589844 94.667969'),
    ]
}.items():
    target = base / (name+'.svg')
    data = target.read_text()
    for old, new in changes:
        assert data.count(old) == 1, old
        data = data.replace(old, new)
    root = ET.fromstring(data)
    assert root.tag.endswith('}svg') and root.get('viewBox')
    assert any(e.tag.endswith('}path') for e in root.iter())
    assert not any(e.tag.endswith('}image') for e in root.iter())
    ids = {e.get('id') for e in root.iter()}
    assert all(v[1:] in ids for e in root.iter() for k,v in e.attrib.items() if k.endswith('href'))
    tmp = target.with_suffix('.tmp')
    tmp.write_text(data)
    tmp.replace(target)
