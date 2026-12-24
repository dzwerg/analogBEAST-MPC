"""Add the momentary WEB dice to the SDK-generated touch pages."""
import json
from pathlib import Path
from gen_ui import Obj, dump_json, entry, button_data

path=Path('build/dzwerg - VST - ANALOGBEAST/Plugin Skins/TUI.json')
# SDK component definitions can contain repeated keys. Preserve their order.
skin=json.loads(path.read_text(),object_pairs_hook=Obj)
tabs=dict(dict(skin)['pageData'])['tabs']
for tab in tabs:
    root=dict(dict(tab)['componentDefinition'])
    root['componentsData'].append(entry(
        'Random','Button',button_data('dice-press.png','dice-idle.png',1,1),
        '1152 506 84 84','No','Show','Always',
        remap=[('Data','ResetOnGestureEnd/Parameter 43')]))
path.write_text(dump_json(skin)+'\n')
