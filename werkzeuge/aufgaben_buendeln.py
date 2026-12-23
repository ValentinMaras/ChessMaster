import json,glob,hashlib,collections,chess
L={p['id']:p for p in json.load(open('puzzles.json'))}
for f in sorted(glob.glob('p*.jsonl')):
    for l in open(f):
        try:p=json.loads(l)
        except: continue
        b=chess.Board(p['f']); ms=p['m'].split()
        for u in ms: b.push_uci(u)
        if any(t.startswith('matt') for t in p['t']): assert b.is_checkmate()
        if not p['t']: p['t']=['gewinn']
        i=hashlib.md5(p['f'].encode()).hexdigest()[:7]; L[i]=dict(id=i,**p)
old={p['id'] for p in json.load(open('puzzles.json'))}; seen={}
for i in sorted(L,key=lambda i:i not in old):
    k=' '.join(L[i]['m'].split()[1:])
    if k in seen and i not in old and len(k)>9: L.pop(i)
    else: seen[k]=1
P=sorted(L.values(),key=lambda p:p['r'])
open('puzzles.json','w').write('[\n'+',\n'.join(json.dumps(p,separators=(',',':')) for p in P)+'\n]')
print(len(P),collections.Counter(t for p in P for t in p['t']).most_common(),collections.Counter(p['r']//200*200 for p in P))
