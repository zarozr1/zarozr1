"""Put the month's ideas into the studio page: python3 studio/build.py [plan.json] -> studio/dist/"""
import json,shutil,sys,pathlib
H=pathlib.Path(__file__).parent;src=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else sorted((H.parent/"plan").glob("20*.json"))[-1]
d=json.load(open(src));L=d if isinstance(d,list) else d["ideas"]
used=set(json.load(open(H/"used.json")).get(src.stem,[]))
L=[{k:x.get(k) for k in("n","cat","star","hook","show","send")} for x in L if x["n"] not in used]
O=H/"dist";shutil.rmtree(O,ignore_errors=True);O.mkdir()
t=(H/"index.html").read_text().replace("/*IDEAS*/[]",json.dumps(L,ensure_ascii=False).replace("<","\\u003c"));(O/"index.html").write_text(t)
for f in("app.js","three.min.js"):shutil.copy(H/f,O/f)
for f in("voices","sfx"):shutil.copytree(H/f,O/f)
print(len(L),"ideas from",src.name)
