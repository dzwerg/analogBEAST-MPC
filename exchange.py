"""Convert one FIELD/WEB JSON patch to XPL or read one MPC XPL."""
import json, os, sys, subprocess, tempfile, shutil
from pathlib import Path
root = Path(__file__).resolve().parent
sys.path.insert(0,str(Path(os.environ.get("MPC_SDK",root/".sdk"))/"tools"))
import presets

def convert(target, src):
    if target=="xpl":
        doc=subprocess.check_output(["node",root/"preset.js","mpc",src])
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            (d/"presets").mkdir()
            (d/"presets/presets.json").write_bytes(doc)
            shutil.copy(root/"plugin.json",d)
            shutil.copytree(root/"build/native",d/"build/native")
            result=presets.build(str(d))
            return Path(result[0]["path"]).read_bytes()
    if target not in ("web","field"):
        raise ValueError("Expected xpl, web or field")
    x=presets.read_xpl(str(src))
    uid,_,_,chunk=presets.fxb_unwrap(x["state"])
    if uid!=int.from_bytes(b'AbM1','big'):
        raise ValueError("Wrong plugin")
    values,_=presets.parse_chunk(chunk)
    params=json.loads((root/"build/params.json").read_text())["params"]
    data={}
    for i,p in enumerate(params[:43]):
        key="p"+str(i if i<21 else i+1)
        v=round(values[key])
        if not p.get("min",0)<=v<=p.get("max",len(p["choices"])-1):
            raise ValueError(key)
        data[key]=["Off","On"][v] if p["kind"]=="bool" else p["choices"][v] if p["kind"]=="choice" else v
    with tempfile.NamedTemporaryFile("w") as f:
        json.dump({"presets":[{"name":x["preset"] or src.stem,"values":data}]},f)
        f.flush()
        return subprocess.check_output(["node",root/"preset.js",target,f.name])

if __name__=="__main__":
    target,src,out=sys.argv[1:]
    payload=convert(target,Path(src))
    with open(out,"xb") as f:
        f.write(payload)
