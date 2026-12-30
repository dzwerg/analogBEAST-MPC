import json,sys,tempfile,subprocess
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from exchange import convert
field=Path(sys.argv[1])
files=[f for f in (field/'analogbeast_field').glob('*.json') if f.name not in ('recipe.json','legacy.json')]
files.append(field/'tests/ab14_wobble_test.json')
def values(path):
    return json.loads(subprocess.check_output(['node','preset.js','web',path]))['values']
with tempfile.TemporaryDirectory() as tmp:
    x=Path(tmp)/'test.xpl'
    j=Path(tmp)/'patch.json'
    for f in files:
        expected=values(f)
        x.write_bytes(convert('xpl',f))
        j.write_bytes(convert('web',x))
        assert values(j)==expected,f
        x.write_bytes(convert('xpl',j))
        j.write_bytes(convert('field',x))
        assert values(j)==expected,f
    print(len(files),'FIELD -> XPL -> WEB -> XPL -> FIELD value round trips OK')
