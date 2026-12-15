"""Prepare the character input for an SVG rig build. Read a JSON request from stdin."""
import json
import math
import re
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])
PREFIX = {"front": "f_", "threeQuarter": "q_", "side": "s_"}
# Wrist at (0,0), fingers up, thumb left. Palm, index, middle, ring, little, thumb.
# Keep the same handles even where a finger curls back over the palm.
POSES = {
    "": (
        "M-56 0 L-82 -51 C-106 -93 -121 -149 -92 -198 C-52 -228 38 -229 92 -194 C116 -154 103 -88 81 -49 L56 0",
        "M-88 -188 L-122 -317 C-134 -371 -78 -387 -66 -330 L-41 -204",
        "M-41 -205 L-57 -359 C-62 -421 3 -430 5 -367 L13 -211",
        "M11 -211 L17 -352 C20 -411 83 -403 78 -344 L65 -200",
        "M66 -198 L88 -309 C97 -361 154 -349 144 -298 L110 -169",
        "M-81 -49 L-140 -87 C-191 -116 -184 -164 -145 -144 C-120 -132 -105 -106 -87 -109 L-76 -105",
    ),
    "Spread": (
        "M-56 0 L-81 -65 C-109 -120 -113 -163 -83 -198 C-42 -231 39 -231 89 -193 C107 -158 99 -108 81 -64 L56 0",
        "M-77 -193 L-156 -331 C-182 -380 -138 -412 -113 -360 L-35 -215",
        "M-27 -218 L-32 -375 C-34 -429 15 -430 16 -375 L17 -218",
        "M23 -215 L84 -357 C105 -407 150 -377 127 -326 L63 -199",
        "M69 -197 L158 -288 C193 -325 222 -278 188 -244 L99 -156",
        "M-91 -76 L-125 -131 C-150 -160 -213 -172 -206 -210 C-198 -258 -149 -231 -117 -198 L-73 -163",
    ),
    "Point": (
        "M-56 0 L-81 -51 C-120 -89 -137 -140 -109 -182 C-63 -218 41 -233 110 -184 C135 -147 116 -88 81 -50 L56 0",
        "M-94 -176 L-98 -360 C-99 -424 -38 -426 -38 -364 L-42 -188",
        "M-47 -179 L-36 -233 C-18 -298 54 -278 43 -227 L21 -165",
        "M16 -165 L38 -217 C65 -277 128 -246 106 -195 L85 -150",
        "M82 -149 L103 -196 C129 -249 174 -202 148 -155 L125 -128",
        "M-96 -74 L-123 -123 C-156 -184 -106 -223 -53 -218 C14 -217 10 -158 -42 -148 L-81 -146",
    ),
    "Fist": (
        "M-56 0 L-81 -65 C-119 -122 -124 -171 -92 -210 C-47 -237 43 -237 91 -207 C114 -172 115 -122 81 -68 L56 0",
        "M-99 -198 L-95 -239 C-90 -290 -33 -290 -36 -237 L-40 -195",
        "M-40 -197 L-36 -247 C-31 -301 22 -301 20 -246 L12 -192",
        "M12 -192 L21 -242 C28 -290 77 -285 71 -237 L60 -184",
        "M60 -184 L72 -226 C82 -266 123 -255 117 -213 L105 -176",
        "M-101 -78 L-122 -127 C-154 -198 -71 -238 -22 -219 C24 -202 3 -163 -43 -162 L-80 -138",
    ),
    "Grip": (
        "M-56 0 L-81 -67 C-114 -124 -118 -175 -90 -219 C-46 -246 44 -241 87 -210 C110 -169 110 -121 81 -68 L56 0",
        "M-86 -194 L-92 -255 C-94 -319 -31 -322 -29 -259 L-28 -189",
        "M-27 -189 L-32 -252 C-37 -309 26 -314 27 -251 L24 -182",
        "M25 -183 L24 -246 C24 -296 78 -296 78 -240 L72 -180",
        "M73 -180 L79 -224 C84 -268 124 -255 120 -213 L109 -175",
        "M-103 -122 L-127 -154 C-166 -205 -129 -270 -89 -268 C-38 -266 -44 -223 -78 -203 L-98 -164",
    ),
    "ThumbsUp": (
        "M-56 0 L-84 -50 C-103 -95 -116 -139 -81 -203 C-50 -238 30 -233 64 -202 C90 -164 92 -91 84 -59 L56 0",
        "M-62 -193 L-59 -236 C-54 -297 125 -290 121 -228 L111 -187",
        "M-48 -147 L-48 -200 C-47 -249 142 -248 136 -188 L127 -143",
        "M-39 -92 L-39 -146 C-39 -198 137 -185 131 -129 L118 -91",
        "M-28 -48 L-28 -93 C-28 -144 121 -122 116 -81 L87 -41",
        "M-86 -92 L-168 -128 C-236 -158 -262 -236 -200 -252 C-160 -268 -128 -236 -104 -218 L-64 -204",
    ),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def length_value(value, what):
    """A unitless or px SVG length; other units cannot be rescaled with the hand."""
    text = str(value).strip()
    text = text[:-2].strip() if text.endswith("px") else text
    try:
        number = float(text)
    except ValueError:
        raise ValueError(f"{what} must be a number or px, not {value!r}") from None
    require(math.isfinite(number), f"Invalid {what}")
    return number


def opacity_value(value, what):
    """An SVG opacity: a number or a percentage."""
    text = str(value).strip()
    try:
        number = float(text[:-1])/100 if text.endswith("%") else float(text)
    except ValueError:
        raise ValueError(f"{what} must be a number or a percentage, not {value!r}") from None
    require(math.isfinite(number), f"Invalid {what}")
    return number


def check_poses(poses):
    expected = ("MLCCCL", "MLCL", "MLCL", "MLCL", "MLCL", "MLCCL")
    require(set(poses) == {"", "Spread", "Point", "Fist", "Grip", "ThumbsUp"}, "Incomplete hand set")
    seen = set()
    for name, paths in poses.items():
        require(len(paths) == 6 and len(set(paths[1:])) == 5, f"{name} needs one palm, four fingers and a thumb")
        require(paths not in seen, f"{name} repeats a pose")
        seen.add(paths)
        for path, commands in zip(paths, expected):
            require(re.sub(r"[-\d ]", "", path) == commands, f"{name} changes the hand outline commands")
        require(paths[0].startswith("M-56 0 ") and paths[0].endswith(" L56 0"), f"{name} moves the wrist")


def outline(d):
    """Sample the sheet's single absolute contour, including the rounded fingertips."""
    number = r"[-+]?(?:\d*\.)?\d+(?:[Ee][-+]?\d+)?"
    pattern = r"[MLQCZ]|" + number
    require(not re.sub(pattern, "", d).replace(",", "").strip(), "Expected absolute M, L, Q, C, Z commands")
    tokens = re.findall(pattern, d)
    require(tokens and tokens[0] == "M" and tokens.count("M") == 1 and tokens[-1] == "Z",
            "Expected a single closed hand outline")
    i, points = 0, []
    while i < len(tokens)-1:
        cmd = tokens[i]
        count = {"M": 2, "L": 2, "Q": 4, "C": 6}.get(cmd)
        require(count and i+count < len(tokens)-1, "Expected an explicit command for each hand segment")
        values = [float(t) for t in tokens[i+1:i+1+count]]
        require(all(math.isfinite(v) for v in values), "Invalid hand coordinate")
        i += 1 + count
        segment = points[-1:] + list(zip(values[::2], values[1::2]))
        steps = 1 if count == 2 else 12
        for j in range(1, steps+1):
            t, curve = j/steps, segment
            while len(curve) > 1:
                curve = [((1-t)*x+t*u, (1-t)*y+t*v) for (x, y), (u, v) in zip(curve, curve[1:])]
            points.append(curve[0])
    return points


def measure(points, wrist, override=False):
    """The long fingertips give the axis. Measure the wrist across that axis, independently.
    With an override the width may stay unmeasured (None): the caller supplies it."""
    local = [(x-wrist[0], y-wrist[1]) for x, y in points]
    radius = max(math.hypot(x, y) for x, y in local)
    tips = [(x, y) for x, y in local if math.hypot(x, y) >= 0.88*radius]
    dx, dy = (sum(v) for v in zip(*tips))
    norm = math.hypot(dx, dy)
    require(norm > 0 and dy > 0, "Expected a relaxed, hanging hand")
    dx, dy = dx/norm, dy/norm
    offsets = [(x*dx+y*dy, x*dy-y*dx) for x, y in local]
    length = max(u for u, _ in offsets)
    # A wrist on the very edge can cut only the round cap. Step inward until the
    # cross section spans the wrist. Keep the first usable width, before the palm widens.
    for fraction in (0.01, 0.04, 0.07, 0.10):
        at = fraction * length
        cuts = [a+(b-a)*(at-u)/(v-u) for (u, a), (v, b) in zip(offsets, offsets[1:]+offsets[:1])
                if min(u, v) <= at < max(u, v)]
        if cuts and min(cuts) < 0 < max(cuts) and max(cuts)-min(cuts) > 0.12 * length:
            break
    else:
        require(override, "Wrist must lie inside the hand opening")
        cuts = None
    return length, (max(cuts)-min(cuts) if cuts else None), math.degrees(math.atan2(dx, -dy)), (dx, dy)


def viewport_size(root):
    """The sheet's viewport in its own units, which SVG percentages resolve against: the viewBox, else width/height."""
    box = [float(v) for v in re.findall(r"[-+]?(?:\d*\.)?\d+(?:[Ee][-+]?\d+)?", root.get("viewBox", ""))]
    if len(box) == 4 and box[2] > 0 and box[3] > 0:
        return box[2], box[3]
    try:
        return length_value(root.get("width", "0"), "width"), length_value(root.get("height", "0"), "height")
    except ValueError:
        return 0.0, 0.0


def shape_outline(el, viewport=(0.0, 0.0)):
    """A filled shape's closed outline as sheet points: a path, rect, circle, ellipse or polygon."""
    tag = el.tag[len(SVG):]
    if tag == "path":
        return outline(el.get("d", ""))
    number = lambda key: length_value(el.get(key, "0"), key)
    if tag == "rect":
        x, y, w, h = number("x"), number("y"), number("width"), number("height")
        # SVG corner radii: each given one resolves on its own axis (a percentage of the viewport's width for
        # rx, its height for ry); an omitted one copies the other's resolved length; then each is at most half
        # its side.
        def radius(value, across, what):
            text = value.strip()
            if text.endswith("%"):
                require(across > 0, f"{what} is a percentage of a sheet with no size")
                return float(text[:-1]) / 100 * across
            return length_value(text, what)
        given_rx = el.get("rx") if el.get("rx") not in (None, "auto") else None
        given_ry = el.get("ry") if el.get("ry") not in (None, "auto") else None
        rx = radius(given_rx, viewport[0], "rx") if given_rx is not None else None
        ry = radius(given_ry, viewport[1], "ry") if given_ry is not None else None
        rx, ry = (rx if rx is not None else ry or 0.0), (ry if ry is not None else rx or 0.0)
        rx, ry = min(rx, w/2), min(ry, h/2)
        if rx <= 0 or ry <= 0:
            return [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
        points = []
        for cx, cy, start in ((x+w-rx, y+ry, -90), (x+w-rx, y+h-ry, 0), (x+rx, y+h-ry, 90), (x+rx, y+ry, 180)):
            for i in range(13):
                a = math.radians(start + 90*i/12)
                points.append((cx+rx*math.cos(a), cy+ry*math.sin(a)))
        return points
    if tag in ("circle", "ellipse"):
        cx, cy = number("cx"), number("cy")
        rx = number("r") if tag == "circle" else number("rx")
        ry = number("r") if tag == "circle" else number("ry")
        return [(cx+rx*math.cos(2*math.pi*i/48), cy+ry*math.sin(2*math.pi*i/48)) for i in range(48)]
    values = [float(v) for v in re.findall(r"[-+]?(?:\d*\.)?\d+(?:[Ee][-+]?\d+)?", el.get("points", ""))]
    return list(zip(values[::2], values[1::2]))


def forearm_cut(view, prefix, side, wrist, axis, length, viewport=(0.0, 0.0)):
    """Where the forearm's visible edge crosses the wrist line, as offsets across the hand's axis (the
    `measure` convention), so the hand's flat cut meets the sleeve or skin on both sides. Every filled shape
    of the forearm that spans the marker on that line counts (skin, sleeve, cuff, stripe) and the outermost
    edges win; a shape that does not reach the wrist (a button up the sleeve) cannot move the cut. Steps a
    little toward the elbow when the line only grazes the forearm's end. None when nothing can be read."""
    group = view.find(f"./{SVG}g[@id='{prefix}lowerArm{side}']")
    if group is None or "transform" in group.attrib:
        return None
    kinds = {SVG+t for t in ("path", "rect", "circle", "ellipse", "polygon", "polyline")}
    inherited = group.get("fill", view.get("fill", "black"))
    filled = [el for el in group if el.tag in kinds and el.get("fill", inherited) != "none"]
    if not filled or any("transform" in el.attrib for el in filled):
        return None
    try:
        shapes = [shape_outline(el, viewport) for el in filled]
    except ValueError:
        return None
    dx, dy = axis
    shapes = [[((x-wrist[0])*dx+(y-wrist[1])*dy, (x-wrist[0])*dy-(y-wrist[1])*dx) for x, y in points]
              for points in shapes if len(points) > 2]
    for fraction in (0.0, -0.02, -0.05, -0.08):
        lows, highs = [], []
        for local in shapes:
            # A hair to each side of the line, so a cuff whose hem ends on it (elbow side) and a trim whose
            # edge starts on it (hand side) both count; a shape's span is the wider of the two reads.
            spans = []
            for nudge in (-1e-4, 1e-4):
                at = (fraction + nudge) * length
                cuts = [a+(b-a)*(at-u)/(v-u) for (u, a), (v, b) in zip(local, local[1:]+local[:1])
                        if min(u, v) <= at < max(u, v)]
                below, above = [c for c in cuts if c < 0], [c for c in cuts if c > 0]
                if below and above:
                    spans.append((max(below), min(above)))
            if spans:
                lows.append(min(low for low, _ in spans))
                highs.append(max(high for _, high in spans))
        if lows:
            return min(lows), max(highs)
    return None


def fixed_fill(root, attrs, name, box, to_local):
    # A gradient relative to each path's box changes paint when a finger bends.
    # Give the hand its own gradient in the shared wrist frame, retaining the stops.
    match = re.fullmatch(r"url\(#([\w.-]+)\)", attrs.get("fill", ""))
    if not match:
        require("url(" not in attrs.get("fill", ""), f"{name} needs a simple paint")
        return
    source = root.find(f".//{SVG}linearGradient[@id='{match[1]}']")
    require(source is not None and source.get("gradientUnits", "objectBoundingBox") == "objectBoundingBox"
            and "gradientTransform" not in source, f"{name} needs a simple linear gradient or a flat fill")
    ident = name+"Skin"
    require(root.find(f".//*[@id='{ident}']") is None, f"Duplicate gradient {ident}")
    gradient = ET.fromstring(ET.tostring(source))
    gradient.set("id", ident)
    gradient.set("gradientUnits", "userSpaceOnUse")
    # The source is laid out on the drawn hand's box, where a box that is not square skews it: colour is
    # constant along lines perpendicular to the gradient in box units, not on the sheet. Find the sheet
    # gradient with the same colour at every point, then carry its ends into the hand's own frame, whose
    # transform keeps angles, so wrist-to-fingertip shading keeps its direction in every pose.
    def fraction(key, default):
        value = source.get(key, default)
        number = float(value[:-1])/100 if value.endswith("%") else float(value)
        require(math.isfinite(number), f"{name} has an invalid gradient end")
        return number
    (x0, y0), (x1, y1) = box
    width, height = x1-x0, y1-y0
    require(width > 0 and height > 0, f"{name} needs an outline with an area")
    gx1, gy1, gx2, gy2 = fraction("x1", "0"), fraction("y1", "0"), fraction("x2", "1"), fraction("y2", "0")
    span = math.hypot(gx2-gx1, gy2-gy1)
    require(span > 1e-6, f"{name} needs a gradient whose two ends differ")
    nx, ny = (gx2-gx1)/span, (gy2-gy1)/span
    mx, my = nx/width, ny/height
    reach = span/(mx*mx+my*my)
    start = (x0+gx1*width, y0+gy1*height)
    end = (start[0]+mx*reach, start[1]+my*reach)
    for suffix, point in (("1", start), ("2", end)):
        u, v = to_local(point)
        gradient.set("x"+suffix, f"{u:.4f}")
        gradient.set("y"+suffix, f"{v:.4f}")
    defs = root.find(f".//{SVG}defs")
    require(defs is not None, "Keep gradients in a defs group")
    defs.append(gradient)
    attrs["fill"] = f"url(#{ident})"


def fit_side(root, view, prefix, side, thumb, wrist_width):
    require(side in ("L", "R") and thumb in ("left", "right"), "Specify the thumb side for hand L or R")
    name = prefix+"hand"+side
    group = view.find(f"./{SVG}g[@id='{name}']")
    marker = view.find(f"./{SVG}g[@id='{prefix}jointWrist{side}']")
    require(group is not None and marker is not None, f"Missing {name} or its wrist marker")
    require(not any(g.get("id", "").startswith(name+"_") for g in view), f"{name} already has poses")
    require(len(marker) == 1 and marker[0].tag == SVG+"circle", f"{name} needs a circular wrist marker")
    require(all("transform" not in el.attrib for el in [group, marker, marker[0], *group]),
            f"{name} and its marker must use the same sheet coordinates")
    # A crease drawn as a stroke only can say fill="none" on itself or inherit it from the hand group.
    inherited_fill = group.get("fill", view.get("fill", root.get("fill")))
    filled = [p for p in group if p.get("fill", inherited_fill) != "none"]
    require(len(filled) == 1 and all(p.tag == SVG+"path" for p in group),
            f"{name} needs a single silhouette. Keep custom artwork as drawn.")
    path = filled[0]
    # Overlapping fitted parts darken where they cross under a translucent fill. fill-opacity is inherited,
    # so the path's own value wins over its group's; a group's `opacity` stays on each pose group and
    # composites the hand as one, so only the path's own `opacity` matters.
    fill_opacity = path.get("fill-opacity", group.get("fill-opacity", view.get("fill-opacity", root.get("fill-opacity", "1"))))
    for key, value in (("fill-opacity", fill_opacity), ("opacity", path.get("opacity", "1"))):
        require(opacity_value(value, key) >= 1,
                f"{name} has a translucent fill; fitted fingers would overlap it. Keep the drawn hand.")
    wrist = tuple(float(marker[0].get(k)) for k in ("cx", "cy"))
    points = outline(path.get("d", ""))
    length, width, angle, axis = measure(points, wrist, override=wrist_width is not None)
    # Offsets across the hand's axis where the flat wrist cut ends, on either side of the marker.
    if wrist_width is not None:
        # The caller measured it: trust any width the hand can hold, without the inferred-width bounds.
        width = length_value(wrist_width, "wrist width")
        require(length > 0 and 0 < width < length, f"{name} wrist width must be positive and shorter than the hand")
        ends = (-width/2, width/2)
    else:
        ends = forearm_cut(view, prefix, side, wrist, axis, length, viewport_size(root))
        if ends is None or not 0.12 < (ends[1]-ends[0])/length < 0.65:
            ends = (-width/2, width/2)
        require(length > 0 and 0.12 < (ends[1]-ends[0])/length < 0.65,
                f"{name} wrist width looks inconsistent with hand length")
    scale = length/410
    # The hand points down on the sheet. Reflect after rotation to put the thumb on its drawn side.
    sign = 1 if thumb == "right" else -1
    transform = (f"translate({wrist[0]} {wrist[1]}) scale({sign} 1) "
                 f"rotate({sign*angle:.4f}) scale({scale:.6f})")
    attrs = {k: v for k, v in path.attrib.items() if k not in ("d", "id")}
    if "fill" not in attrs:
        attrs["fill"] = group.get("fill", view.get("fill", root.get("fill", "black")))
    xs, ys = [x for x, _ in points], [y for _, y in points]
    turn = math.radians(sign*angle)

    def to_local(point):
        # Undo translate(wrist), scale(sign 1), rotate(sign*angle), scale(scale), in that order.
        x, y = (point[0]-wrist[0])*sign, point[1]-wrist[1]
        x, y = x*math.cos(turn)+y*math.sin(turn), -x*math.sin(turn)+y*math.cos(turn)
        return x/scale, y/scale

    fixed_fill(root, attrs, name, ((min(xs), min(ys)), (max(xs), max(ys))), to_local)
    inherited = view.get("stroke-width", root.get("stroke-width", "1"))
    stroke = attrs.get("stroke-width", group.get("stroke-width", inherited))
    if stroke:
        attrs["stroke-width"] = f"{length_value(stroke, 'stroke-width')/scale:.5f}"
    # Only change the palm's two wrist endpoints. Scaling the whole set by wrist width distorts fingers.
    # Each end goes where the cut meets the forearm, carried into the hand's frame; the marker stays the pivot.
    dx, dy = axis
    sides = sorted(to_local((wrist[0]+t*dy, wrist[1]-t*dx))[0] for t in ends)
    left, right = f"{sides[0]:.3f}", f"{sides[1]:.3f}"
    slot = list(view).index(group)
    view.remove(group)
    for index, (pose, paths) in enumerate(POSES.items()):
        ident = name+"_"+pose if pose else name
        target = ET.Element(SVG+"g", {**group.attrib, "id": ident, "transform": transform})
        for part, d in enumerate(paths):
            if part == 0:
                d = d.replace("M-56 0", f"M{left} 0").replace("L56 0", f"L{right} 0")
            ET.SubElement(target, SVG+"path", {**attrs, "d": d})
        view.insert(slot+index, target)


def fit(request):
    check_poses(POSES)
    svg, name, hands = request["svg"], request["view"], request["hands"]
    require(name in PREFIX and isinstance(hands, dict) and hands, "Choose a view and at least one hand")
    require(isinstance(svg, str) and "<!DOCTYPE" not in svg, "A character sheet cannot contain a doctype")
    root = ET.fromstring(svg)
    require(root.tag == SVG+"svg", "Expected an SVG character sheet")
    view = root.find(f"./{SVG}g[@id='view_{name}']")
    prefix = PREFIX[name]
    if view is None:
        require(root.get("data-view", "front") == name and not any(
            g.get("id", "").startswith("view_") for g in root), f"Missing view {name}")
        view, prefix = root, ""
    widths = request.get("wristWidths", {})
    require(isinstance(widths, dict) and widths.keys() <= hands.keys(), "Widths must name selected hands")
    for side, thumb in hands.items():
        fit_side(root, view, prefix, side, thumb, widths.get(side))
    return {"svg": ET.tostring(root, encoding="unicode"), "view": name}


if __name__ == "__main__":
    try:
        json.dump(fit(json.load(sys.stdin)), sys.stdout)
    except (KeyError, TypeError, ValueError, ET.ParseError) as error:
        sys.exit(f"Cannot fit hand poses. {error}")
