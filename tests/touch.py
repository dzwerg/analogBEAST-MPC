"""Check the actual distribution, including every page and hardware binding."""
import json
from zipfile import ZipFile

with ZipFile('dist/analogbeast-0.1.3-mpc.zip') as archive:
    assert archive.testzip() is None
    def read(name):
        return archive.read(next(p for p in archive.namelist() if p.endswith('/'+name)))
    assert json.loads(read('plugin.json'))['version']=='0.1.3'
    for bits,machine in [(32,40),(64,183)]:
        elf=read(f'analogbeast-arm{bits}.so')
        assert elf[:4]==b'\x7fELF' and int.from_bytes(elf[18:20],'little')==machine
    tabs=json.loads(read('TUI.json'))['pageData']['tabs']
    assert [t['tabName'] for t in tabs]==['OSC','MIX','FILTER','MOD','AMP']
    for i,t in enumerate(tabs):
        assert t['fnKeyIndex']==i
        parts=t['componentDefinition']['componentsData']
        dice,=[p for p in parts if 'Parameter 43' in json.dumps(p)]
        cd=dice['componentData']
        assert cd['type']=='Button' and cd['name']=='Random'
        assert dice['handle remapping']['map']==[{'key':'Data','value':'ResetOnGestureEnd/Parameter 43'}]
        assert dice['bounds']['acceptsHWFocus']=='No'
        assert dice['bounds']['bounds']=='1152 506 84 84'
        assert cd['data']['numButtonsInGroup']==1 and cd['data']['gestureBehaviour']=='Instant'
        for face in ['onImage','offImage']:
            assert read(cd['data'][face]).startswith(b'\x89PNG')
    maps=json.loads(read('Q-Links.json'))['Screen Mode Q-Links']['map']
    assert len(maps)==5 and all(43 not in m['Q-Links'].values() for m in maps)
print('ZIP, ARM32/64, five momentary buttons, tab indices and Q-Links OK')
from pathlib import Path
import tempfile,sys
sys.path.insert(0,str(Path.cwd()))
from exchange import convert
with ZipFile('dist/analogbeast-0.1.3-mpc.zip') as archive, tempfile.TemporaryDirectory() as tmp:
    files=sorted(f for f in archive.namelist() if f.endswith('.xpl'))
    assert len(files)==39
    for i,f in enumerate(files):
        path=Path(tmp)/Path(f).name
        path.write_bytes(archive.read(f))
        actual=json.loads(convert('web',path))
        import subprocess
        expected=json.loads(subprocess.check_output(['node','preset.js','web','presets/presets.json',str(i)]))
        assert actual['values']==expected['values'] and actual['name']==expected['name'],f
print('39 packed XPL files decoded and compared')
