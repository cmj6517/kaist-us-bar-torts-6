import json, sys
from pathlib import Path
HERE=str(Path(__file__).resolve().parent)
sys.path.insert(0,'.')
from scripts_data import LECTURES
d=json.load(open(HERE+'/../audio/durations.json'))
bad=[]
for L in LECTURES:
    no=str(L['no'])
    for s in L['slides']:
        dur=d.get(no,{}).get(s['id'])
        if dur is None: bad.append((no,s['id'],'MISSING',0)); continue
        exp=len(s['narration'])/7.13+1.5
        r=dur/exp
        if r<0.85 or r>1.2: bad.append((no,s['id'],round(dur,1),round(exp,1),round(r,2)))
    tot=sum(d.get(no,{}).get(s['id'],0) or 0 for s in L['slides'])
    print(f"lec{no}: {len(L['slides'])} slides, total {tot:.1f}s = {int(tot//60)}:{tot%60:04.1f}")
print('flagged:', [b for b in bad if b[2]!='MISSING']); print('missing:', sum(1 for b in bad if b[2]=='MISSING'))
