"""From points in the picture to points in the room. Centimetres: x right, y up from the floor, z toward the camera.
The picture is always 1280 points high; how wide it is comes from its shape (720 for 9:16, 1280 for 1:1, 2276 for 16:9). The camera stands at (0, high, 0) and looks `down` degrees below level."""
import json, math
def points(size):
    """How wide the picture is in picture points, from the video's [width, height]. Its height is always 1280."""
    w, h = size or (9, 16); wide = 2 * round(640 * w / h); return 720 if abs(wide - 720) < 8 else wide

class V(tuple):
    def __new__(cls, *a): return tuple.__new__(cls, a[0] if len(a) == 1 else a)
    def __add__(s, o): return V(a + b for a, b in zip(s, o))
    def __sub__(s, o): return V(a - b for a, b in zip(s, o))
    def __mul__(s, k): return V(a * k for a in s)
    def dot(s, o): return sum(a * b for a, b in zip(s, o))
    def long(s): return math.sqrt(s.dot(s))
    def unit(s): return s * (1 / (s.long() or 1))
    def cross(s, o): return V(s[1]*o[2]-s[2]*o[1], s[2]*o[0]-s[0]*o[2], s[0]*o[1]-s[1]*o[0])
def mix(a, b, k): return a + (b - a) * k

class Cam:
    """A filmed camera. It stands at `at` (x, z) on the floor, `high` cm up, on the `yaw` side of what it films (0: it looks along -z), and looks `down` degrees below level."""
    wide = 720  # of every picture of this video, set by the world
    def __init__(self, high, down, fov, at=(0, 0), yaw=0):
        self.high, self.down, self.fov, self.yaw, self.o = high, down, fov, yaw, V(at[0], high, at[1])
        self.f = 640 / math.tan(math.radians(fov / 2))
        self.c, self.s = math.cos(math.radians(down)), math.sin(math.radians(down))
        self.cy, self.sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    def ray(self, px, py):  # goes 1 cm along the way the camera looks
        x, y = (px - self.wide / 2) / self.f, (640 - py) / self.f; z = -self.c - y * self.s
        return V(x * self.cy + z * self.sy, y * self.c - self.s, z * self.cy - x * self.sy)
    def at(self, px, py, deep): return self.o + self.ray(px, py) * deep
    def on_y(self, px, py, y): r = self.ray(px, py); return self.o + r * ((y - self.high) / r[1])
    def on_z(self, px, py, z): r = self.ray(px, py); return self.o + r * ((z - self.o[2]) / r[2])
    def on_x(self, px, py, x): r = self.ray(px, py); return self.o + r * ((x - self.o[0]) / r[0])
    def own(self, p):  # right, up and away from the camera
        d = p - self.o; x, z = d[0] * self.cy - d[2] * self.sy, d[0] * self.sy + d[2] * self.cy
        return V(x, d[1] * self.c - z * self.s, -d[1] * self.s - z * self.c)
    def deep(self, p): return self.own(p)[2]
    def px(self, p): x, y, d = self.own(p); return self.wide / 2 + x / d * self.f, 640 - y / d * self.f
    def reach(self, start, px, py, long, near=True):
        """The point on this pixel that is `long` cm from `start`: the nearer or the farther one. A bone has a fixed length, that gives its depth."""
        o = self.o; r = self.ray(px, py); q = start - o
        b, a = r.dot(q), r.dot(r); d = b * b - a * (q.dot(q) - long * long)
        return o + r * ((b - math.sqrt(max(0, d)) * (1 if near else -1)) / a)




def turned(yaw, pitch, roll):
    """Columns x, y, z of the turn that three.js makes from Euler(pitch, yaw, roll, 'YXZ')."""
    a, b, c = (math.radians(x) for x in (pitch, yaw, roll))
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return V(cb*cc + sb*sa*sc, ca*sc, -sb*cc + cb*sa*sc), V(-cb*sc + sb*sa*cc, ca*cc, sb*sc + cb*sa*cc), V(sb*ca, -sa, cb*ca)
def put(m, p): return m[0] * p[0] + m[1] * p[1] + m[2] * p[2]
def angles(x, y, z):
    """Yaw, pitch and roll of a frame given by its three axes."""
    if math.hypot(z[0], z[2]) < 0.003: return V(math.degrees(math.atan2(-x[2], x[0])), math.copysign(90, -z[1]), 0)  # straight up or down: a level thigh. Yaw and roll are one there
    return V(math.degrees(math.atan2(z[0], z[2])), math.degrees(-math.asin(max(-1, min(1, z[1])))), math.degrees(math.atan2(x[1], y[1])))
def flat(points, digits=1): return [round(x, digits) for p in points for x in p]

# ---- plain blocks. Detail goes only to what the user wants to change; for a camera change that is nothing.
EYE, PLATE, KEY = '#15181b', '#e9ecee', '#f0b41c'  # what they use is yellow, so it stands out
HER, HIM, OTHER = '#e0692a', '#2c6fd1', '#3c9a5f'  # one colour for each person, the same in every shot
PAINT = ['#e0692a', '#2c6fd1', '#3c9a5f', '#b8323f', '#1795a5', '#5d6b1f', '#d64f9b', '#2b2f8f', '#a67c52', '#5c6470', '#e58ac0', '#7fb2e8', '#8fd18a', '#1f1f24']
def like(a, b):
    """Two colours one can't tell apart."""
    return math.dist(*([int(x[i:i + 2], 16) for i in (1, 3, 5)] for x in (a, b))) < 60
def r1(x): return round(x, 1)
def slab(color, size, at, turn=None, round_=0, **k):
    turn = (0, turn, 0) if isinstance(turn, (int, float)) else turn   # one number: turned on the floor
    return {'box': [r1(x) for x in size], 'at': [r1(x) for x in at], 'color': color, **({'turn': turn} if turn else {}), **({'round': round_} if round_ else {}), **k}
def person_block(color, size, can=False, plate=None):
    """One piece of a stand-in: a box, or an oval can."""
    w, h, d = size
    one = {'can': [w / 2, w / 2, h], 'scale': [1, 1, round(d / w, 3)], 'color': color} if can else {'box': list(size), 'round': 1.2, 'color': color}
    return [one] + ([{'box': [plate[0], plate[1], 1.4], 'at': [0, plate[2], round(d / 2 + 0.3, 1)], 'color': PLATE}] if plate else [])
EYES = V(0, 0.4, 10)  # from the middle of the head block, which is as big as a head with its hair and neck
def head_block(color, can=False, wide=19.5):
    return person_block(color, (wide, 29, 20), can) + [{'ball': 1.8, 'at': [s * 3.6, EYES[1], EYES[2] - (0.5 if can else 0)], 'color': EYE} for s in (-1, 1)]
def window(w, h, at):
    x, y, z = at; bar = '#d5d9d6'
    return [slab('#f6f8f1', (w, h, 2), at, glow=True), slab(bar, (3, h, 3), (x, y, z + 2)), slab(bar, (w, 3, 3), (x, y, z + 2)),
            *[slab(bar, (3.5, h + 3.5, 4), (x + s * w / 2, y, z + 1)) for s in (-1, 1)], *[slab(bar, (w + 3.5, 3.5, 4), (x, y + s * h / 2, z + 1)) for s in (-1, 1)]]
def frame(side, up):
    """The turn of a block whose long side goes `up` and whose left hand is at `side`."""
    y = V(up).unit(); z = V(side).cross(y).unit(); return angles(y.cross(z), y, z)
def floor(color, line, x0, x1, z0, z1, step=40):
    out = [slab(color, (x1 - x0, 4, z1 - z0), ((x0 + x1) / 2, -2, (z0 + z1) / 2))]
    x = math.ceil(x0 / step) * step
    while x < x1: out.append(slab(line, (0.9, 0.5, z1 - z0), (x, 0.05, (z0 + z1) / 2))); x += step
    z = math.ceil(z0 / step) * step
    while z < z1: out.append(slab(line, (x1 - x0, 0.5, 0.9), ((x0 + x1) / 2, 0.05, z))); z += step
    return out
def along(a, b, to):
    """Middle and turn of a thing that reaches from b up to a, with its flat side toward `to`."""
    y = (a - b).unit(); m = (a + b) * 0.5; z = to - m; z = (z - y * z.dot(y)).unit(); return m, angles(y.cross(z), y, z)
def shell(color, line, wall, x0, x1, z0, z1, top=270):
    """Floor and four plain walls."""
    m, w, d = (x0 + x1) / 2, x1 - x0, z1 - z0
    return floor(color, line, x0, x1, z0, z1) + [slab(wall, (w + 12, top, 6), (m, top / 2, z)) for z in (z0 - 3, z1 + 3)] + [slab(wall, (6, top, d + 12), (x, top / 2, (z0 + z1) / 2)) for x in (x0 - 3, x1 + 3)]
