"""How the blocks of a 3D move. steady() keeps every turn smooth between two samples; look() reads a finished 3D the way the board plays it
and says what a viewer sees first: a part that jumps or flickers, and a head, arm or leg that comes off the body.

The board goes straight from one (yaw, pitch, roll) to the next. When a block points straight up or down, or at the viewer, its long side level,
yaw and roll can stand for the same turn in many ways, and the way between two of them is a flip."""
import math
from _lift import V, turned, angles, put
JUMP, FLICK, STEP, GAP = 24, 11, 16, 2   # degrees between two samples, degrees to and fro, cm between two samples, cm between two parts
def apart(A, B):
    """Degrees between two turns."""
    c = (A[0].dot(B[0]) + A[1].dot(B[1]) + A[2].dot(B[2]) - 1) / 2
    return math.degrees(math.acos(max(-1, min(1, c)))) if c < 0.9999 else math.degrees(math.sqrt(max(0, (3 - A[0].dot(B[0]) - A[1].dot(B[1]) - A[2].dot(B[2])))))
def three(a): return [V(a[i:i + 3]) for i in range(0, len(a), 3)]
def halfway(A, B):
    y = (A[1] + B[1]).unit(); z = A[2] + B[2]; z = (z - y * z.dot(y)).unit(); return y.cross(z), y, z
def flips(E, M):
    """How far the board is from the true way in the middle between two samples, at most."""
    return max((apart(turned(*((a + b) * 0.5)), halfway(A, B)) for a, b, A, B in zip(E, E[1:], M, M[1:]) if a != b and apart(A, B) < 120), default=0)
def follow(M):
    """Yaw, pitch and roll of every sample, each as near as possible to the one before."""
    out = []
    for m in M:
        e = angles(*m); q = out[-1] if out else e; tries = []
        near = lambda e: V(*(x + 360 * round((y - x) / 360) for x, y in zip(e, q)))
        if abs(m[2][1]) > 0.9998:  # straight up or down: only yaw and roll together say something
            yaw = math.degrees(math.atan2(-m[0][2], m[0][0])); s = 1 if e[1] > 0 else -1; tries.append(near(V(yaw + s * q[2], s * 90, q[2])))
        tries += [near(e), near(V(e[0] + 180, 180 - e[1], e[2] + 180))]; good = [t for t in tries if apart(turned(*t), m) < 0.6] or [near(e)]; out.append(min(good, key=lambda t: (t - q).long()))
    return out
WAYS = (((1, 0, 0), (0, 0, 1), (0, -1, 0)), ((0, 1, 0), (0, 0, 1), (1, 0, 0)))   # the same block with another side called up
def steady(b):
    """A block whose turns the board can follow. One that is fine stays as it is, to the byte."""
    if len(b['turn']) < 6: return b
    E = three(b['turn']); M = [turned(*e) for e in E]; bad = flips(E, M)
    if bad < 2.5: return b
    F = follow(M); best = (flips(F, M), b['parts'], F)
    if best[0] > 2.5 and len(b['parts']) == 1 and all('box' in p and 'turn' not in p for p in b['parts']):
        for w in WAYS:
            w = [V(*x) for x in w]; N = [tuple(put(m, x) for x in w) for m in M]; F = follow(N); k = flips(F, N)
            if k < best[0]: side = lambda v, f: [round(f(x.dot(V(v))), 1) + 0.0 for x in w]; best = (k, [{**p, 'box': side(p['box'], abs), **({'at': side(p['at'], float)} if 'at' in p else {})} for p in b['parts']], F)
    return {**b, 'parts': best[1], 'turn': [round(x, 1) for e in best[2] for x in e]} if best[0] < bad else b

def at(a, k): n = len(a) // 3 - 1; i = min(int(k), n); j = min(i + 1, n); return V(a[3*i:3*i+3]) + (V(a[3*j:3*j+3]) - V(a[3*i:3*i+3])) * (min(k, n) - i)
def ends(b, P, M):
    """The two joints of an arm or leg."""
    s = b['parts'][0]['box']; k = s.index(max(s)); return [P + M[k] * (z * (s[k] / 2 - 1.8)) for z in (1, -1)]
def outside(s, P, M, p): q = p - P; return V(*(max(0, abs(q.dot(M[k])) - s[k] / 2) for k in range(3))).long()
def look(d):
    """What a viewer sees at once, in plain words."""
    hz, say, who = d['hz'], [], {}; [who.setdefault(b['name'], []).append(b) for b in d['moving']]
    cuts = [c['from'] * hz for c in d.get('cameras', [])[1:]]
    for n, B in who.items():
        folk = len(B) > 1 and any(sum('ball' in p for p in b['parts']) > 1 for b in B) and len(B) >= 6; names = [f'part {i + 1} of {n}' if len(B) > 1 else f'the {n}' for i in range(len(B))]
        limbs = folk and len(B[2:]) % 2 == 0 and all(len(b['parts']) == 1 and 'box' in b['parts'][0] for b in B[2:]) and 'box' in B[0]['parts'][0] and sum('ball' in p for p in B[0]['parts']) == 0 and len(B[1]['parts']) == 3
        if limbs: names = [f'the {x} of {n}' for x in ['body', 'head', 'right thigh', 'right shin', 'left thigh', 'left shin'] + ['one upper arm', 'one forearm', 'other upper arm', 'other forearm'][:len(B) - 6]]
        L = max(len(b[k]) // 3 for b in B for k in ('at', 'turn')); pose = [[(at(b['at'], k / 2), turned(*at(b['turn'], k / 2))) for k in range(2 * L - 1)] for b in B]
        for b, name, P in zip(B, names, pose):  # jumps: one step much bigger than those beside it; flicker: away and back
            size = max(max(p['box']) if 'box' in p else p['can'][2] if 'can' in p else 2 * p['ball'] for p in b['parts'])
            if size < 7 or len(P) < 5 or limbs and name.split(' of ')[0] not in ('the body', 'the head'): continue
            W = [apart(p[1], q[1]) for p, q in zip(P, P[1:])]; G = [(q[0] - p[0]).long() for p, q in zip(P, P[1:])]; hit = []
            for i in range(len(W)):
                if any(abs((i + 0.5) / 2 - c) < 1.2 for c in cuts): continue
                if any(p[0][1] < -100 for p in P[max(0, i - 1):i + 5]): continue   # it goes out of sight or comes back: x.gone, or it is not there yet
                side = W[max(0, i - 4):max(0, i - 1)] + W[i + 2:i + 5]; go = G[max(0, i - 4):max(0, i - 1)] + G[i + 2:i + 5]
                if W[i] * 2 > (45 if ' arm' in name or 'forearm' in name else (34 if 'shin' in name else JUMP) * d.get('fast', 1)) and W[i] > 4 * (sorted(side)[len(side) // 2] if side else 0) + 3: hit.append((W[i] * 2, i, 'jumps', f'{W[i] * 2:.0f} degrees'))
                if G[i] * 2 > (24 if 'forearm' in name else STEP) * (1.6 if len(side) < 6 else 1) * d.get('fast', 1) and G[i] > 4 * (sorted(go)[len(go) // 2] if go else 0) + 2: hit.append((G[i] * 2, i, 'jumps', f'{G[i] * 2:.0f} cm'))
                if W[i] * 2 * hz / 24 > 40: hit.append((W[i] * 2, i, 'turns wildly', f'{W[i] * 2:.0f} degrees'))
                if i + 1 < len(W) and min(W[i], W[i + 1]) > (28 if ' arm' in name or 'forearm' in name else (15 if 'thigh' in name or 'shin' in name else FLICK) * d.get('fast', 1)) and apart(P[i][1], P[i + 2][1]) < 0.4 * (W[i] + W[i + 1]): hit.append((W[i], i, 'flickers', f'{W[i]:.0f} degrees to and fro'))
                if i + 2 < len(P) - 2 and i % 2 == 0:
                    a, m, c = P[i][0], P[i + 2][0], P[i + 4][0] if i + 4 < len(P) else P[i][0]; x, y = (m - a).long(), (c - m).long()
                    if i + 4 < len(P) and min(x, y) > 6 and (c - a).long() < 0.4 * (x + y): hit.append((x, i, 'flickers', f'{x:.0f} cm to and fro'))
            if hit: w = max(hit); say.append(f'{name} {w[2]} at {w[1] / 2 / hz:.1f} s, {w[3]} from one picture to the next' + (f' ({len(hit)} times)' if len(hit) > 1 else ''))
        if not limbs: continue
        off = {}
        for k in range(0, 2 * L - 1, 2):
            Q = [p[k] for p in pose]; body = B[0]['parts'][0]['box']; tall = body.index(max(body)); h = B[1]['parts'][0]['box'][1]; chin = Q[1][0] - Q[1][1][1] * (h / 2)
            if tall != 1 and [round(x) for x in body] != [round(x) for x in B[0]['parts'][0]['box']]: continue
            up = Q[0][1][tall] * (1 if (Q[1][0] - Q[0][0]).dot(Q[0][1][tall]) > 0 else -1); e = chin - (Q[0][0] + up * (body[tall] / 2)); high = e.dot(up); to = {'the head|the body': high if high > 0 else 0, 'the head|the body, sideways': max(0, (e - up * high).long() - 8), 'the head|the body, sunk in': max(0, -high - 4)}
            for i in range(2, len(B), 2):
                a, c = ends(B[i], *Q[i]), ends(B[i + 1], *Q[i + 1]); x, y = min(((p, q) for p in a for q in c), key=lambda z: (z[0] - z[1]).long()); top = a[1] if x is a[0] else a[0]
                one, two = (('thigh', 'shin') if i < 6 else ('upper arm', 'forearm')); to[f'the {two}|the {one}'] = max(to.get(f'the {two}|the {one}', 0), (x - y).long()); to[f'the {one}|the body'] = max(to.get(f'the {one}|the body', 0), outside(body, *Q[0], top))
            for j, g in to.items():
                if g > (GAP if 'head' in j else GAP + 1) and g > off.get(j, (0, 0))[0]: off[j] = (g, k / 2 / hz)
        off = {j: v for j, v in off.items() if 'head' in j}   # nobody sees arms and legs in the board
        hips = [p[0] - p[1][1] * (B[0]['parts'][0]['box'][1] / 2) for p in pose[0][::2]]; go = max(math.hypot(h[0] - hips[0][0], h[2] - hips[0][2]) for h in hips)
        k = B[2]['parts'][0]['box']; k = k.index(max(k)); level = all(abs(p[1][k][1]) < 0.35 for p in pose[2])
        if level and go > 20: say.append(f'{n} sits, but the hips travel {go:.0f} cm. If it is the camera that moves: s.camera_follows({n}). If they get up or sit down, tell it')
        for j, (g, t) in off.items(): a, b_ = j.split('|'); say.append(f'{a} of {n} comes off {b_}: {g:.0f} cm at {t:.1f} s' if 'sunk' not in j else f'{a} of {n} sinks {g + 4:.0f} cm into the body at {t:.1f} s')
    return say
