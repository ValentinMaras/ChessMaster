// Schachregeln und Computergegner. Läuft in der Seite (Regeln) und als Worker (Suche).
// Brett: 0x88, Feld = Reihe*16 + Linie, a1 = 0. Figuren: 1 Bauer 2 Springer 3 Läufer 4 Turm 5 Dame 6 König, Schwarz negativ.
// Zug als Zahl: von | nach<<7 | Umwandlung<<14 | Kennzeichen<<17 (1 Schlag, 2 en passant, 4 Doppelschritt, 8 Rochade).
(function (root) {
'use strict';
const START = 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1';
const CH = ' pnbrqk';
const N_D = [33, 31, 18, 14, -33, -31, -18, -14], B_D = [17, 15, -17, -15], R_D = [16, -16, 1, -1], K_D = [...B_D, ...R_D];
const from = m => m & 127, to = m => (m >> 7) & 127, promo = m => (m >> 14) & 7, flag = m => m >> 17;
const sq = s => (s.charCodeAt(1) - 49) * 16 + s.charCodeAt(0) - 97;
const name = i => 'abcdefgh'[i & 7] + ((i >> 4) + 1);

let seed = 20240611;
const rnd = () => { seed ^= seed << 13; seed ^= seed >>> 17; seed ^= seed << 5; return seed | 0; };
const Z1 = new Int32Array(13 * 128).map(rnd), Z2 = new Int32Array(13 * 128).map(rnd);
const C1 = new Int32Array(16).map(rnd), C2 = new Int32Array(16).map(rnd), E1 = new Int32Array(128).map(rnd), E2 = new Int32Array(128).map(rnd);
const S1 = rnd(), S2 = rnd();
const CR = new Uint8Array(128).fill(15); CR[0] = 13; CR[4] = 12; CR[7] = 14; CR[112] = 7; CR[116] = 3; CR[119] = 11;

const VAL = [0, 100, 320, 330, 500, 950, 0];
// Felderwerte aus Sicht von Weiß, Reihe 8 zuerst
const T = {
 1: [0,0,0,0,0,0,0,0, 50,50,50,50,50,50,50,50, 10,10,20,30,30,20,10,10, 5,5,10,25,25,10,5,5, 0,0,0,20,20,0,0,0, 5,-5,-10,0,0,-10,-5,5, 5,10,10,-20,-20,10,10,5, 0,0,0,0,0,0,0,0],
 2: [-50,-40,-30,-30,-30,-30,-40,-50, -40,-20,0,0,0,0,-20,-40, -30,0,10,15,15,10,0,-30, -30,5,15,20,20,15,5,-30, -30,0,15,20,20,15,0,-30, -30,5,10,15,15,10,5,-30, -40,-20,0,5,5,0,-20,-40, -50,-40,-30,-30,-30,-30,-40,-50],
 3: [-20,-10,-10,-10,-10,-10,-10,-20, -10,0,0,0,0,0,0,-10, -10,0,5,10,10,5,0,-10, -10,5,5,10,10,5,5,-10, -10,0,10,10,10,10,0,-10, -10,10,10,10,10,10,10,-10, -10,5,0,0,0,0,5,-10, -20,-10,-10,-10,-10,-10,-10,-20],
 4: [0,0,0,0,0,0,0,0, 5,10,10,10,10,10,10,5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, 0,0,0,5,5,0,0,0],
 5: [-20,-10,-10,-5,-5,-10,-10,-20, -10,0,0,0,0,0,0,-10, -10,0,5,5,5,5,0,-10, -5,0,5,5,5,5,0,-5, 0,0,5,5,5,5,0,-5, -10,5,5,5,5,5,0,-10, -10,0,5,0,0,0,0,-10, -20,-10,-10,-5,-5,-10,-10,-20],
 6: [-30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -20,-30,-30,-40,-40,-30,-30,-20, -10,-20,-20,-20,-20,-20,-20,-10, 20,20,0,0,0,0,20,20, 20,30,10,0,0,10,30,20],
 7: [-50,-40,-30,-20,-20,-30,-40,-50, -30,-20,-10,0,0,-10,-20,-30, -30,-10,20,30,30,20,-10,-30, -30,-10,30,40,40,30,-10,-30, -30,-10,30,40,40,30,-10,-30, -30,-10,20,30,30,20,-10,-30, -30,-30,0,0,0,0,-30,-30, -50,-30,-30,-30,-30,-30,-30,-50]
};
const PST = [null]; // PST[p][feld] für Weiß; Schwarz über feld^112
for (let p = 1; p < 8; p++) { const a = new Int16Array(128); for (let r = 0; r < 8; r++) for (let f = 0; f < 8; f++) a[r * 16 + f] = T[p][(7 - r) * 8 + f]; PST.push(a); }
const PASSED = [0, 5, 10, 20, 40, 70, 120, 0];

function Game(fen) {
  const b = new Int8Array(128), k = [0, 0]; // k[0] weißer, k[1] schwarzer König
  let s = 1, cas = 0, ep = -1, half = 0, full = 1, h1 = 0, h2 = 0, st = [];
  const g = { b, get turn() { return s; }, get half() { return half; }, get hist() { return st; } };

  const hp = (p, i) => { const z = (p + 6) * 128 + i; h1 ^= Z1[z]; h2 ^= Z2[z]; };
  g.load = f => {
    const x = f.trim().split(/\s+/); b.fill(0); st = []; h1 = h2 = 0;
    x[0].split('/').forEach((row, i) => { let c = 0; for (const ch of row) { if (ch >= '1' && ch <= '8') c += +ch; else { const lo = ch.toLowerCase(), p = CH.indexOf(lo) * (lo === ch ? -1 : 1), q = (7 - i) * 16 + c++; b[q] = p; hp(p, q); if (p === 6) k[0] = q; if (p === -6) k[1] = q; } } });
    s = x[1] === 'b' ? -1 : 1; cas = 0; for (const c of x[2] || '-') cas |= { K: 1, Q: 2, k: 4, q: 8 }[c] || 0;
    ep = x[3] && x[3] !== '-' ? sq(x[3]) : -1; half = +x[4] || 0; full = +x[5] || 1;
    if (ep >= 0 && !epOk()) ep = -1;
    h1 ^= C1[cas]; h2 ^= C2[cas]; if (ep >= 0) { h1 ^= E1[ep]; h2 ^= E2[ep]; } if (s < 0) { h1 ^= S1; h2 ^= S2; }
    return g;
  };
  // ep nur merken, wenn ein Bauer dort schlagen könnte
  const epOk = () => { const r = ep - 16 * s; return (!((r + 1) & 136) && b[r + 1] === s) || (!((r - 1) & 136) && b[r - 1] === s); };
  g.fen = () => {
    let o = '';
    for (let r = 7; r >= 0; r--) { let e = 0; for (let f = 0; f < 8; f++) { const p = b[r * 16 + f]; if (!p) e++; else { if (e) o += e; e = 0; const c = CH[Math.abs(p)]; o += p > 0 ? c.toUpperCase() : c; } } if (e) o += e; if (r) o += '/'; }
    return `${o} ${s > 0 ? 'w' : 'b'} ${['K', 'Q', 'k', 'q'].filter((_, i) => cas >> i & 1).join('') || '-'} ${ep >= 0 ? name(ep) : '-'} ${half} ${full}`;
  };
  // Greift Seite a das Feld i an?
  const att = g.attacked = (i, a) => {
    let t = i - 15 * a; if (!(t & 136) && b[t] === a) return true;
    t = i - 17 * a; if (!(t & 136) && b[t] === a) return true;
    for (const d of N_D) { t = i + d; if (!(t & 136) && b[t] === 2 * a) return true; }
    for (let j = 0; j < 8; j++) {
      const d = K_D[j], sl = j < 4 ? 3 * a : 4 * a; t = i + d;
      if (!(t & 136) && b[t] === 6 * a) return true;
      while (!(t & 136)) { const p = b[t]; if (p) { if (p === sl || p === 5 * a) return true; break; } t += d; }
    }
    return false;
  };
  g.inCheck = () => att(k[s > 0 ? 0 : 1], -s);
  g.king = c => k[c > 0 ? 0 : 1];

  const gen = (out, caps) => {
    const push = (f, t, fl) => out.push(f | t << 7 | fl << 17);
    const pawn = (f, t, fl) => { const r = t >> 4; if (r === 0 || r === 7) { for (const q of caps ? [5] : [5, 4, 3, 2]) out.push(f | t << 7 | q << 14 | fl << 17); } else push(f, t, fl); };
    for (let i = 0; i < 120; i++) {
      if (i & 136) { i += 7; continue; }
      const p = b[i] * s; if (p <= 0) continue;
      if (p === 1) {
        let t = i + 16 * s; const last = (t >> 4) === 0 || (t >> 4) === 7;
        if (!b[t] && (!caps || last)) { pawn(i, t, 0); if (!caps && (i >> 4) === (s > 0 ? 1 : 6) && !b[t + 16 * s]) push(i, t + 16 * s, 4); }
        for (const d of [15, 17]) { t = i + d * s; if (t & 136) continue; if (b[t] * s < 0) pawn(i, t, 1); else if (t === ep) push(i, t, 3); }
      } else if (p === 2 || p === 6) {
        for (const d of p === 2 ? N_D : K_D) { const t = i + d; if (t & 136) continue; const q = b[t] * s; if (q < 0) push(i, t, 1); else if (!q && !caps) push(i, t, 0); }
        if (p === 6 && !caps) {
          const w = s > 0 ? 0 : 2;
          if (cas >> w & 1 && !b[i + 1] && !b[i + 2] && !att(i, -s) && !att(i + 1, -s)) push(i, i + 2, 8);
          if (cas >> w & 2 && !b[i - 1] && !b[i - 2] && !b[i - 3] && !att(i, -s) && !att(i - 1, -s)) push(i, i - 2, 8);
        }
      } else for (const d of p === 3 ? B_D : p === 4 ? R_D : K_D) {
        let t = i + d;
        while (!(t & 136)) { const q = b[t] * s; if (q > 0) break; if (q < 0) { push(i, t, 1); break; } if (!caps) push(i, t, 0); t += d; }
      }
    }
    return out;
  };
  // Zug ausführen; false (und zurückgenommen), wenn der eigene König im Schach stünde
  const make = g.make = m => {
    const f = from(m), t = to(m), fl = flag(m), p = b[f], ct = fl & 2 ? t - 16 * s : t, c = b[ct];
    st.push({ m, c, cas, ep, half, h1, h2 });
    if (c) { hp(c, ct); b[ct] = 0; }
    hp(p, f); b[f] = 0; const np = promo(m) ? promo(m) * s : p; b[t] = np; hp(np, t);
    if (p === 6 * s) k[s > 0 ? 0 : 1] = t;
    if (fl & 8) { const rf = t > f ? t + 1 : t - 2, rt = t > f ? t - 1 : t + 1; hp(b[rf], rf); hp(b[rf], rt); b[rt] = b[rf]; b[rf] = 0; }
    h1 ^= C1[cas]; h2 ^= C2[cas]; cas &= CR[f] & CR[t]; h1 ^= C1[cas]; h2 ^= C2[cas];
    if (ep >= 0) { h1 ^= E1[ep]; h2 ^= E2[ep]; }
    half = c || Math.abs(p) === 1 ? 0 : half + 1; if (s < 0) full++;
    s = -s; h1 ^= S1; h2 ^= S2;
    ep = fl & 4 ? t + 16 * s : -1; if (ep >= 0 && !epOk()) ep = -1;
    if (ep >= 0) { h1 ^= E1[ep]; h2 ^= E2[ep]; }
    if (att(k[s > 0 ? 1 : 0], s)) { unmake(); return false; }
    return true;
  };
  const unmake = g.unmake = () => {
    const u = st.pop(); if (!u) return 0; s = -s; if (s < 0) full--;
    const m = u.m, f = from(m), t = to(m), fl = flag(m);
    b[f] = promo(m) ? s : b[t]; b[t] = 0; if (u.c) b[fl & 2 ? t - 16 * s : t] = u.c;
    if (b[f] === 6 * s) k[s > 0 ? 0 : 1] = f;
    if (fl & 8) { const rf = t > f ? t + 1 : t - 2, rt = t > f ? t - 1 : t + 1; b[rf] = b[rt]; b[rt] = 0; }
    ({ cas, ep, half, h1, h2 } = u); return m;
  };
  g.moves = () => gen([], false).filter(m => make(m) && (unmake(), true));
  g.uci = m => name(from(m)) + name(to(m)) + (promo(m) ? CH[promo(m)] : '');
  g.find = u => g.moves().find(m => g.uci(m) === u);
  g.san = (m, L = 'SLTDK') => {
    const f = from(m), t = to(m), p = Math.abs(b[f]); let o;
    if (flag(m) & 8) o = t > f ? 'O-O' : 'O-O-O';
    else if (p === 1) o = (flag(m) & 1 ? 'abcdefgh'[f & 7] + 'x' : '') + name(t) + (promo(m) ? '=' + L[promo(m) - 2] : '');
    else {
      const same = g.moves().filter(x => to(x) === t && from(x) !== f && b[from(x)] === b[f]).map(from); let d = '';
      if (same.length) d = same.every(x => (x & 7) !== (f & 7)) ? 'abcdefgh'[f & 7] : same.every(x => x >> 4 !== f >> 4) ? (f >> 4) + 1 : name(f);
      o = L[p - 2] + d + (flag(m) & 1 ? 'x' : '') + name(t);
    }
    make(m); if (g.inCheck()) o += g.moves().length ? '+' : '#'; unmake(); return o;
  };
  const reps = () => { let n = 0; for (let i = st.length - 2, e = Math.max(0, st.length - half); i >= e; i -= 2) if (st[i].h1 === h1 && st[i].h2 === h2) n++; return n; };
  const thin = () => { let mi = 0; for (let i = 0; i < 120; i++) { if (i & 136) { i += 7; continue; } const p = Math.abs(b[i]); if (p === 1 || p === 4 || p === 5) return false; if (p === 2 || p === 3) mi++; } return mi < 2; };
  // '' läuft noch, sonst: matt, patt, wdh, 50, material
  g.over = () => !g.moves().length ? (g.inCheck() ? 'matt' : 'patt') : thin() ? 'material' : half >= 100 ? '50' : reps() >= 2 ? 'wdh' : '';

  // ---------- Bewertung, aus Sicht der Seite am Zug ----------
  const pf = [new Int8Array(10), new Int8Array(10)], pb = [new Int8Array(10), new Int8Array(10)];
  const evaluate = g.evaluate = () => {
    let mg = 0, eg = 0, ph = 0, wb = 0, bb = 0, wm = 0, bm = 0, pw = 0; const P = [], R = [];
    pf[0].fill(0); pf[1].fill(0); pb[0].fill(9); pb[1].fill(-1);
    for (let i = 0; i < 120; i++) {
      if (i & 136) { i += 7; continue; }
      const p = b[i]; if (!p) continue; const a = Math.abs(p), c = p > 0 ? 1 : -1, j = c > 0 ? i : i ^ 112;
      if (a === 6) { mg += c * PST[6][j]; eg += c * PST[7][j]; continue; }
      const v = VAL[a] + PST[a][j]; mg += c * v; eg += c * (a === 1 ? VAL[1] + 10 : v);
      if (c > 0) wm += VAL[a]; else bm += VAL[a];
      if (a === 1) { pw++; const x = (i & 7) + 1, r = i >> 4; P.push(i); if (c > 0) { pf[0][x]++; if (r < pb[0][x]) pb[0][x] = r; } else { pf[1][x]++; if (r > pb[1][x]) pb[1][x] = r; } }
      else {
        ph += a < 4 ? 1 : a === 4 ? 2 : 4;
        if (a === 3) { if (c > 0) wb++; else bb++; }
        if (a === 4) R.push(i);
        if (a === 3 || a === 4 || a === 5) { let n = 0; for (const d of a === 3 ? B_D : a === 4 ? R_D : K_D) { let t = i + d; while (!(t & 136)) { n++; if (b[t]) break; t += d; } } n = c * (a === 5 ? n : 3 * n); mg += n; eg += n; }
      }
    }
    if (wb > 1) { mg += 30; eg += 45; } if (bb > 1) { mg -= 30; eg -= 45; }
    for (const i of P) {
      const c = b[i], me = c > 0 ? 0 : 1, x = (i & 7) + 1, r = i >> 4;
      if (pf[me][x] > 1) { mg -= c * 8; eg -= c * 12; }
      if (!pf[me][x - 1] && !pf[me][x + 1]) { mg -= c * 12; eg -= c * 12; }
      const o = pb[1 - me], ahead = q => c > 0 ? highest(1, q) > r : lowest(0, q) < r;
      if (!ahead(x - 1) && !ahead(x) && !ahead(x + 1)) {
        const rr = c > 0 ? r : 7 - r; mg += c * PASSED[rr] / 2; eg += c * PASSED[rr];
        const z = i + 16 * c, ds = q => Math.max(Math.abs((q & 7) - (z & 7)), Math.abs((q >> 4) - (z >> 4)));
        eg += c * rr * 3 * (ds(k[1 - me]) - ds(k[me]));
      }
    }
    for (const i of R) { const c = b[i] > 0 ? 1 : -1, x = (i & 7) + 1, me = c > 0 ? 0 : 1; if (!pf[me][x]) mg += c * (pf[1 - me][x] ? 12 : 24); }
    for (const c of [1, -1]) { // Bauernschutz vor dem König
      const i = k[c > 0 ? 0 : 1]; if ((c > 0 ? i >> 4 : 7 - (i >> 4)) > 1) continue; let n = 0;
      for (const d of [15, 16, 17]) { const t = i + d * c; if (!(t & 136) && b[t] === c) n++; } mg += c * n * 10;
    }
    if (!pw && Math.abs(wm - bm) > 300) { // Mattführung: Gegnerkönig an den Rand, eigenen heran
      const w = wm > bm ? 1 : -1, l = k[w > 0 ? 1 : 0], me = k[w > 0 ? 0 : 1], lf = l & 7, lr = l >> 4;
      let edge = Math.max(3 - lf, lf - 4) + Math.max(3 - lr, lr - 4);
      if (w > 0 ? wm < 700 && wb === 1 : bm < 700 && bb === 1) { let d = 0; for (let i = 0; i < 120; i++) if (!(i & 136) && b[i] === 3 * w) d = ((i >> 4) + i) & 1; const c = d ? [7, 112] : [0, 119]; edge = 7 - Math.min(...c.map(q => Math.abs((q & 7) - lf) + Math.abs((q >> 4) - lr))) ; edge *= 2; }
      eg += w * (edge * 20 + (14 - Math.abs((me & 7) - lf) - Math.abs((me >> 4) - lr)) * 8);
    }
    ph = Math.min(24, ph); let v = (mg * ph + eg * (24 - ph)) / 24;
    if (!pw && Math.max(wm, bm) < 400) v = 0;
    return Math.round(v * s) + 8;
  };
  const highest = (_, q) => pb[1][q] ?? -1, lowest = (_, q) => pb[0][q] ?? 9;

  // ---------- Suche ----------
  const TS = 1 << 18, tk1 = new Int32Array(TS), tk2 = new Int32Array(TS), tm = new Int32Array(TS), tv = new Int32Array(TS), td = new Int8Array(TS), tf = new Uint8Array(TS);
  const hist = new Int32Array(128 * 128), kill = Array.from({ length: 80 }, () => [0, 0]);
  const MATE = 30000; let nodes = 0, end = 0, stop = false;
  const tick = () => { if (!(++nodes & 1023) && Date.now() > end) stop = true; };
  const order = (L, best, ply) => { const w = L.map(m => m === best ? 1e9 : flag(m) & 1 ? 1e7 + 1000 * Math.abs(b[to(m)] || 1) - Math.abs(b[from(m)]) + promo(m) * 900 : promo(m) ? 9e6 + promo(m) : ply >= 0 && kill[ply][0] === m ? 8e6 : ply >= 0 && kill[ply][1] === m ? 7e6 : hist[from(m) * 128 + to(m)]); const ix = L.map((_, i) => i).sort((x, y) => w[y] - w[x]); return ix.map(i => L[i]); };
  const quiet = (al, be, ply) => {
    tick(); if (stop) return 0;
    const chk = ply < 60 && g.inCheck(); let v = -MATE + ply;
    if (!chk) { v = evaluate(); if (v >= be) return v; if (v > al) al = v; }
    let any = false; const sv = v;
    for (const m of order(gen([], !chk), 0, -1)) {
      if (!chk && !promo(m) && sv + VAL[Math.abs(b[to(m)]) || 1] + 200 < al) continue;
      if (!make(m)) continue; any = true; const x = -quiet(-be, -al, ply + 1); unmake(); if (stop) return 0;
      if (x > v) { v = x; if (x > al) al = x; if (x >= be) return x; }
    }
    return chk && !any ? -MATE + ply : v;
  };
  const ab = (d, al, be, ply, nul) => {
    if (ply && (half >= 100 || reps() || thin())) return 0;
    const chk = g.inCheck(); if (chk && ply < 40) d++;
    if (d <= 0 || ply > 60) return quiet(al, be, ply);
    tick(); if (stop) return 0;
    const ix = h1 & (TS - 1); let best = 0;
    if (tk1[ix] === h1 && tk2[ix] === h2) {
      best = tm[ix]; if (td[ix] >= d && ply) { let v = tv[ix]; if (v > MATE - 200) v -= ply; else if (v < -MATE + 200) v += ply; const f = tf[ix]; if (f === 1 || (f === 2 && v >= be) || (f === 3 && v <= al)) return v; }
    }
    if (nul && !chk && d > 2 && be < MATE - 200) {
      let big = false; for (let i = 0; i < 120; i++) if (!(i & 136) && b[i] * s > 1 && b[i] * s < 6) { big = true; break; }
      if (big && evaluate() >= be) { const e = ep, x1 = h1, x2 = h2; if (ep >= 0) { h1 ^= E1[ep]; h2 ^= E2[ep]; } ep = -1; s = -s; h1 ^= S1; h2 ^= S2; const hf = half; half = 0; const v = -ab(d - 3, -be, -be + 1, ply + 1, false); s = -s; ep = e; h1 = x1; h2 = x2; half = hf; if (stop) return 0; if (v >= be) return be; }
    }
    let v = -MATE * 2, a0 = al, bm = 0, n = 0;
    for (const m of order(gen([], false), best, ply)) {
      if (!make(m)) continue; n++; const q = !(flag(m) & 1) && !promo(m); let x;
      if (n === 1) x = -ab(d - 1, -be, -al, ply + 1, true);
      else { const r = q && n > 4 && d > 2 && !chk ? (n > 12 ? 2 : 1) : 0; x = -ab(d - 1 - r, -al - 1, -al, ply + 1, true); if (x > al && (r || x < be)) x = -ab(d - 1, -be, -al, ply + 1, true); }
      unmake(); if (stop) return 0;
      if (x > v) { v = x; bm = m; if (x > al) al = x; if (x >= be) { if (q) { if (kill[ply][0] !== m) kill[ply] = [m, kill[ply][0]]; hist[from(m) * 128 + to(m)] += d * d; } break; } }
    }
    if (!n) return chk ? -MATE + ply : 0;
    tk1[ix] = h1; tk2[ix] = h2; tm[ix] = bm; td[ix] = d; tf[ix] = v >= be ? 2 : v > a0 ? 1 : 3; tv[ix] = v > MATE - 200 ? v + ply : v < -MATE + 200 ? v - ply : v;
    return v;
  };
  // Alle Wurzelzüge: {ms, depth, exact}. exact = jeder Zug mit eigenem Wert (für schwache Stufen)
  g.search = ({ ms = 500, depth = 40, exact = false } = {}) => {
    end = Date.now() + ms; stop = false; nodes = 0; hist.fill(0); let L = g.moves().map(m => ({ m, v: 0 })), out = L[0] ? { m: L[0].m, v: 0, d: 0 } : null;
    if (!L.length) return null;
    for (let d = 1; d <= depth; d++) {
      let al = -MATE * 2; const R = [];
      for (const { m } of L) {
        make(m); let x;
        if (exact || !R.length) x = -ab(d - 1, -MATE * 2, MATE * 2, 1, true);
        else { x = -ab(d - 1, -al - 1, -al, 1, true); if (!stop && x > al) x = -ab(d - 1, -MATE * 2, -al, 1, true); }
        unmake(); if (stop) break; R.push({ m, v: x }); if (x > al) { al = x; if (!exact) out = { m, v: x, d }; }
      }
      if (stop) break;
      if (exact) R.sort((x, y) => y.v - x.v); else R.sort((x, y) => (y.m === out.m) - (x.m === out.m));
      L = R; if (exact) out = { m: L[0].m, v: L[0].v, d }; if (Math.abs(out.v) > MATE - 200 && MATE - Math.abs(out.v) <= d) break;
    }
    out.list = L; out.nodes = nodes; return out;
  };
  return g.load(fen || START);
}

// Spielstufen: Rechentiefe, Bedenkzeit, Streuung (in Hundertstelbauern), Anteil gedankenloser Züge
const LEVELS = [
  { n: 'Erste Schritte', depth: 1, noise: 260, slip: .35 }, { n: 'Einsteiger', depth: 1, noise: 130, slip: .16 }, { n: 'Anfänger', depth: 2, noise: 90, slip: .07 },
  { n: 'Hobbyspieler', depth: 2, noise: 45, slip: .02 }, { n: 'Geübt', depth: 3, noise: 25, slip: 0 }, { n: 'Fortgeschritten', depth: 5, noise: 0, slip: 0, ms: 900 }, { n: 'Volle Stärke', depth: 40, noise: 0, slip: 0, ms: 2500 }];
function pick(g, lv) {
  const L = LEVELS[lv];
  if (!L.noise) return g.search({ ms: L.ms, depth: L.depth }).m;
  const r = g.search({ ms: 3000, depth: L.depth, exact: true }).list;
  if (Math.random() < L.slip) return r[Math.floor(Math.random() * r.length)].m;
  let best = null, bv = -1e9; for (const x of r) { const v = x.v + (Math.random() - .5) * 2 * L.noise; if (v > bv) { bv = v; best = x.m; } } return best;
}
root.Chess = { Game, START, LEVELS, pick, from, to, promo, flag, sq, name };

if (typeof document === 'undefined' && typeof root.postMessage === 'function') {
  const g = Game();
  root.onmessage = e => {
    const { id, fen, moves = [], level, ms, depth } = e.data; g.load(fen || START); for (const u of moves) g.make(g.find(u));
    if (level != null) { const m = pick(g, level); root.postMessage({ id, uci: m ? g.uci(m) : null }); return; }
    const r = g.search({ ms, depth }); root.postMessage(r ? { id, uci: g.uci(r.m), v: r.v, d: r.d } : { id, uci: null });
  };
}
})(typeof self !== 'undefined' ? self : globalThis);
