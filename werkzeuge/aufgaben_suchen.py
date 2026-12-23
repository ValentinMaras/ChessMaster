import chess, chess.engine as ce, random, json, sys, time
seed=int(sys.argv[1]); T=time.time()+float(sys.argv[2]); random.seed(seed)
out=open(f'p{seed}.jsonl','a')
SF='/usr/games/stockfish'
P=ce.SimpleEngine.popen_uci(SF); A=ce.SimpleEngine.popen_uci(SF)
for e in(P,A): e.configure({'Threads':1,'Hash':32})
OP='''e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d3 d6
e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Be7
e4 e5 Nf3 Nc6 d4 exd4 Nxd4 Nf6 Nc3 Bb4
e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4
e4 e5 f4 exf4 Nf3 g5
e4 e5 Nc3 Nf6 f4 d5
e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6
e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 g6
e4 c5 Nc3 Nc6 g3 g6
e4 e6 d4 d5 Nc3 Nf6 Bg5 Be7
e4 e6 d4 d5 e5 c5 c3 Nc6
e4 c6 d4 d5 Nc3 dxe4 Nxe4 Bf5
e4 c6 d4 d5 e5 Bf5
e4 d5 exd5 Qxd5 Nc3 Qa5
e4 d6 d4 Nf6 Nc3 g6
e4 Nf6 e5 Nd5 d4 d6
d4 d5 c4 e6 Nc3 Nf6 Bg5 Be7
d4 d5 c4 c6 Nf3 Nf6 Nc3 dxc4
d4 d5 c4 dxc4 Nf3 Nf6 e3 e6
d4 d5 Bf4 Nf6 e3 c5 c3 Nc6
d4 Nf6 c4 g6 Nc3 Bg7 e4 d6
d4 Nf6 c4 e6 Nc3 Bb4 e3 O-O
d4 Nf6 c4 g6 Nc3 d5 cxd5 Nxd5
d4 Nf6 c4 e6 Nf3 b6
d4 Nf6 Bg5 Ne4 Bf4 d5
d4 f5 g3 Nf6 Bg2 e6
c4 e5 Nc3 Nf6 Nf3 Nc6
Nf3 d5 g3 Nf6 Bg2 e6 O-O Be7'''.split('\n')
V={1:1,2:3,3:3,4:5,5:9,6:100}
def mat(b,c): return sum(V[p.piece_type]*(1 if p.color==c else -1) for p in b.piece_map().values() if p.piece_type!=6)
def an(b,n,k=2):
    r=A.analyse(b,ce.Limit(nodes=n),multipv=k); return [(x['score'].pov(b.turn),x['pv'][0]) for x in r]
def cp(s): return s.score(mate_score=100000)
def tryp(b0,last,first):
    b=b0.copy(stack=False); b.push(last); c=b.turn; s0=mat(b0,c); start=b.copy(stack=False)
    r=an(b,120000)
    if not r: return
    best=r[0][0]; line=[]
    m=best.mate()
    if m and 0<m<=4:
        while True:
            r=an(b,90000); s,mv=r[0]; k=s.mate()
            if not k or k<0 or k!=m: return
            if m>1 and len(r)>1 and r[1][0].mate() and 0<r[1][0].mate()<=m: return
            line.append(mv); b.push(mv); m-=1
            if b.is_checkmate(): break
            if m==0: return
            r=an(b,70000,1); 
            if r[0][0].mate()!=-m: return
            line.append(r[0][1]); b.push(r[0][1])
        return line,True
    if best.is_mate() or cp(best)<220: return
    while len(line)<9:
        r=an(b,120000)
        s,mv=r[0]
        if s.is_mate() and len(line)==0: return
        if cp(s)<200: return
        if len(r)>1 and cp(r[1][0])>70 and not (line and cp(s)-cp(r[1][0])>=250):
            break
        line.append(mv); b.push(mv)
        if b.is_game_over(): break
        o=an(b,70000,1)[0][1]; line.append(o); b.push(o)
    if len(line)%2==0 and line: line.pop()
    if not line: return
    b=start.copy(stack=False)
    for x in line: b.push(x)
    if mat(b,c)-mat(start,c)<2: return
    # Gewinn muss auch nach Rueckschlag bestehen
    o=an(b,70000,1)
    if o:
        b2=b.copy(stack=False); b2.push(o[0][1])
        if mat(b2,c)-mat(start,c)<1: return
        if cp(o[0][0])>-180: return
    if len(line)==1 and b0.is_capture(last) and line[0].to_square==last.to_square: return
    return line,False
def themes(start,line,mate):
    t=set(); c=start.turn; b=start.copy(stack=False); m0=mat(b,c)
    if mate: t.add('matt%d'%((len(line)+1)//2))
    hist=[]
    for i,mv in enumerate(line):
        pre=b.copy(stack=False)
        if i%2==0:
            if mv.promotion: t.add('umwandlung')
            tgt=mv.to_square
            for a in pre.attackers(not c,tgt):
                if pre.is_pinned(not c,a) and tgt not in pre.pin(not c,a): t.add('fesselung')
            b.push(mv)
            pt=b.piece_type_at(tgt)
            # Gabel: Ziele, von denen eines spaeter mit dieser Figur geschlagen wird
            tg=[]
            for q in b.attacks(tgt):
                p=b.piece_at(q)
                if p and p.color!=c and p.piece_type!=1 and (p.piece_type==6 or V[p.piece_type]>V[pt] or not b.attackers(not c,q)): tg.append(q)
            if i+2<len(line):
                n=line[i+2]; opp=line[i+1]
                cap=b.piece_at(n.to_square)
                if n.from_square==tgt and cap and cap.color!=c:
                    if len(tg)>=2 and n.to_square in tg: t.add('gabel')
                    if pt in(3,4,5) and opp.from_square in b.attacks(tgt) and n.to_square not in b.attacks(tgt) and opp.from_square in chess.SquareSet.between(tgt,n.to_square) and V[b.piece_type_at(opp.from_square)]>=V[cap.piece_type]: t.add('spiess')
                if n.from_square!=tgt and cap and mv.from_square in chess.SquareSet.between(n.from_square,n.to_square) and pre.piece_type_at(n.from_square) in(3,4,5): t.add('abzug')
            if b.is_check() and any(k!=tgt for k in b.checkers()) and not pre.is_castling(mv): t.add('abzug')
        else:
            b.push(mv)
            if mat(b,c)-m0<=-2 : t.add('opfer')
    if mate:
        k=b.king(not c); ch=b.checkers()
        r=chess.square_rank(k); 
        if r==(0 if c==chess.BLACK else 7) and all(chess.square_rank(x)==r and b.piece_type_at(x) in(4,5) for x in ch):
            f=[q for q in b.attacks(k) if chess.square_rank(q)!=r]
            if sum(1 for q in f if b.color_at(q)==(not c))>=2: t.add('grundreihe')
        if len(ch)==1 and b.piece_type_at(list(ch)[0])==2 and all(b.color_at(q)==(not c) for q in b.attacks(k)): t.add('erstickt')
    elif len(line)==1 and start.is_capture(line[0]) and not start.is_en_passant(line[0]) and not start.attackers(not c,line[0].to_square): t.add('haengend')
    return sorted(t)
def rate(start,line,mate):
    n=(len(line)+1)//2; f=line[0]
    r=([0,650,1150,1600,1950][n] if mate else [0,850,1250,1600,1850,2050][n])
    cap=start.is_capture(f); chk=start.gives_check(f)
    if not cap and not chk: r+=220
    if cap and V.get(start.piece_type_at(f.to_square) or 1,1)<V[start.piece_type_at(f.from_square)] and n>1: r+=120
    d=1
    for d in range(1,13):
        A.configure({'Clear Hash':None}) if 0 else None
        x=A.analyse(start,ce.Limit(depth=d),game=object())
        if x['pv'][0]==f: break
    r+=35*(d-1)+(start.legal_moves.count()-30)*3
    return int(max(450,min(2500,r)))
def pre(b):
    # schnelle Vorauswahl: gibt es einen Zug, der gabelt, aufspiesst oder abzieht?
    c=b.turn
    for m in b.legal_moves:
        pt=b.piece_type_at(m.from_square); cap=b.is_capture(m); b.push(m); t=m.to_square; k=0; line=False
        if not (b.attackers(not c,t) and not b.attackers(c,t)):
            for q in b.attacks(t):
                p=b.piece_at(q)
                if p and p.color!=c and p.piece_type!=1:
                    if p.piece_type==6 or V[p.piece_type]>V[pt] or not b.attackers(not c,q): k+=1
                    if pt in(3,4,5) and p.piece_type in(5,6):
                        x=[z for z in chess.SquareSet.ray(t,q) if q in chess.SquareSet.between(t,z) and b.piece_at(z)]
                        x.sort(key=lambda z:chess.square_distance(q,z))
                        if x and b.color_at(x[0])!=c and b.piece_type_at(x[0]) not in(1,6): line=True
        dis=b.is_check() and any(z!=t for z in b.checkers()) and pt!=6
        b.pop()
        if k>=2 or line or dis: return True
    return False
WANT={'gabel':1,'spiess':1,'fesselung':1,'abzug':.4,'erstickt':1}
seen=set(); n=0
while time.time()<T:
    b=chess.Board(); L=random.choice(OP).split(); L=L[:random.randint(4,len(L))]
    for s in L: b.push_san(s)
    e=random.choice([1320,1320,1450,1600,1800,2100])
    P.configure({'UCI_LimitStrength':True,'UCI_Elo':e})
    prev=0; got=0; dec=0
    while not b.is_game_over() and b.ply()<130 and time.time()<T:
        if random.random()<.09: mv=random.choice(list(b.legal_moves))
        else: mv=P.play(b,ce.Limit(nodes=500)).move
        b0=b.copy(stack=False); b.push(mv)
        if b.is_game_over(): break
        if not pre(b): prev=0 if abs(prev)<150 else prev; continue
        r=an(b,8000); s=r[0][0]; v=cp(s); s2=cp(r[1][0]) if len(r)>1 else -99999
        ok=(s.is_mate() and 0<s.mate()<=4 and prev<99000 ) or (v>=220 and s2<100 and 1)
        if ok and got<4:
            try: q=tryp(b0,mv,0)
            except Exception as ex: q=None; print(ex,file=sys.stderr)
            if q:
                line,mate=q; k=b.board_fen()
                if k not in seen:
                    seen.add(k); got+=1; n+=1
                    st=b.copy(stack=False)
                    TT=themes(st,line,mate)
                    if not any(random.random()<WANT.get(t,0) for t in TT): continue
                    out.write(json.dumps(dict(f=b0.fen(),m=' '.join(x.uci() for x in [mv]+line),t=themes(st,line,mate),r=rate(st,line,mate)))+'\n'); out.flush()
        prev=-v if False else v if False else -v
        # prev: Bewertung aus Sicht des naechsten Loesers (= jetzt nicht am Zug)
        dec=dec+1 if abs(v)>450 else 0
        if dec>22 and not s.is_mate(): break
