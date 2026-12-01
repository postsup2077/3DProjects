"""Eiki SSL-0 front Elevator Foot (322-20401) replacement, v5. Parametric CadQuery.

v5: the stud was sawn off, so it is now a plain threaded rod. It is bonded into a keyed
BLIND hole from the bracket face; the rod end bears on the hole floor (the load is compression).

Final part coordinates: E (rubber-foot screw at the end away from the guide bar) at the
origin, X toward the guide-bar end, Z=0 = FLOOR side (rubber feet, ribbed pockets),
Z=BODY_T = BRACKET face. Viewed from +Z (bracket face up, E on the left) the stud and the
guide bar sit on the -Y side, exactly like the broken casting lying face-up.

Print: floor side down on the bed, no supports (pockets are bridged, longest span ~18 mm).
Run:   python3 elevator_foot_v4.py OUTDIR
"""
import math, sys
import cadquery as cq
from geom import V4 as G4

# ------------------------------------------------------------------ parameters
EE        = G4["EE"]            # foot-screw spacing (not fit-critical)
S_XY      = G4["S"]             # stud centre, floor frame
G_XY      = G4["G"]             # guide bar centre, floor frame
H_XY      = G4["H"]             # bracket-screw clearance holes, floor frame
BOSS_R    = G4["BOSS_R"]

BODY_T    = 14.3   # centre body thickness (caliper 14.27)
TAB_T     = 5.5    # end-tab thickness under the rubber feet (photo ~5)
RAMP_E    = (-3.0, 16.0)        # X range of the slope up from the E tab (photo)
RAMP_EP   = (EE - 11.0, EE + 2.0)  # X range of the slope down to the E' tab (photo)
WALL      = 2.6    # rim and rib thickness on the floor side
WEB_T     = 5.0    # solid web under the bracket face inside the pockets
POCKET_X  = (22.0, 118.0)       # pockets stop at 118: arm toward E' is SOLID (original broke ~120)

STUD_D       = 11.8  # blind hole for the sawn stud: thread OD 11.38 (caliper) + 0.4 for epoxy
STUD_EMBED   = 9.0   # depth the rod goes in. Every mm here is a mm less elevator reach (see notes)
STUD_KEYS    = 6     # axial key slots so the cured epoxy plug cannot spin in the PETG
STUD_KEY_W   = 1.6
STUD_KEY_R   = 7.1   # slot outer radius (hole radius 5.9 + 1.2)
STUD_VENT_D  = 1.6   # vent through the floor so trapped air/epoxy can escape
ID_TEXT      = "EIKI SSL"      # change to your model / serial, e.g. "SSL-O / 3580"
ID_XY        = (143.0, 0.0)   # part frame
ID_SIZE      = 4.2
STUD_BOSS = 12.0
GUIDE_D   = 7.0    # M5 guide-bar thread, deliberately oversize so it self-aligns (+-0.85 mm float)
GUIDE_CB_D= 17.0   # floor-side counterbore for an M5 fender washer (15 mm) + lock washer + nut
GUIDE_WEB = 5.5    # material left under the guide bar = clamp thickness (original web est.)
GUIDE_BOSS= 11.0
H_D       = 10.0   # clearance for M4 screw heads (original holes ~8.7)
FOOT_SCREW_D = 3.0 # pilot for the original M3.5x10 rubber-foot screws (thread-forming in PETG)

def _outline_wire():
    pts = G4["TOP"] + G4["BOT"]
    w = cq.Workplane("XY").polyline(pts).close().extrude(1)
    w = w.union(cq.Workplane("XY").pushPoints([(0, 0), (EE, 0)]).circle(BOSS_R).extrude(1))
    return w.faces("<Z").val().outerWire()

def _profile_cutter():
    """Thickness profile in XZ: tabs at the ends, ramps, flat body."""
    a0, a1 = RAMP_E
    b0, b1 = RAMP_EP
    pts = [(-20, 0), (EE + 20, 0), (EE + 20, TAB_T), (b1, TAB_T), (b0, BODY_T),
           (a1, BODY_T), (a0, TAB_T), (-20, TAB_T)]
    return cq.Workplane("XZ").polyline(pts).close().extrude(-40, both=True)

def build_floor_frame(plate_t=None):
    """Body in the floor frame (+Y = stud side seen from the floor). Mirrored on export."""
    wire = _outline_wire()
    if plate_t:
        body = cq.Workplane("XY").add(wire).toPending().extrude(plate_t)
        return body, plate_t
    body = cq.Workplane("XY").add(wire).toPending().extrude(BODY_T).intersect(_profile_cutter())

    # floor-side pockets
    inner = wire.offset2D(-WALL, "intersection")[0]
    pocket = cq.Workplane("XY").add(inner).toPending().extrude(BODY_T - WEB_T)
    x0, x1 = POCKET_X
    pocket = pocket.intersect(cq.Workplane("XY").box(x1 - x0, 80, 40, centered=(False, True, False)).translate((x0, 0, 0)))
    keep = (cq.Workplane("XY").box(EE, WALL, 40, centered=(False, True, False))                    # long rib
            .union(cq.Workplane("XY").box(WALL, 80, 40).translate((S_XY[0] - 3.0, 0, 0)))         # cross rib by stud
            .union(cq.Workplane("XY").box(WALL, 80, 40).translate((50.0, 0, 0)))                  # cross rib, E arm
            .union(cq.Workplane("XY").center(*S_XY).circle(STUD_BOSS).extrude(40))
            .union(cq.Workplane("XY").center(*G_XY).circle(GUIDE_BOSS).extrude(40)))
    for xy in H_XY:
        keep = keep.union(cq.Workplane("XY").center(*xy).circle(H_D / 2 + 2.2).extrude(40))
    # fill slivers: stud boss down to the long rib, H1 boss across to the stud cross rib
    keep = keep.union(cq.Workplane("XY").center(S_XY[0], S_XY[1] / 2).rect(12.0, S_XY[1]).extrude(40))
    hx, hy = H_XY[0]
    rx = S_XY[0] - 3.0
    keep = keep.union(cq.Workplane("XY").center((hx + rx) / 2, (hy - 25) / 2).rect(rx - hx, 25 + hy).extrude(40))
    body = body.cut(pocket.cut(keep))

    # guide: floor-side counterbore, leaves GUIDE_WEB under the bracket face
    body = body.cut(cq.Workplane("XY").center(*G_XY).circle(GUIDE_CB_D / 2).extrude(BODY_T - GUIDE_WEB))
    return body, BODY_T

def add_holes(body, h, stud_d, guide_d, foot_d, h_d):
    for xy, d in [(S_XY, stud_d), (G_XY, guide_d), ((0, 0), foot_d), ((EE, 0), foot_d)] + [(xy, h_d) for xy in H_XY]:
        if d is None:
            continue
        body = body.cut(cq.Workplane("XY").center(*xy).circle(d / 2).extrude(h + 2).translate((0, 0, -1)))
    return body

def to_part_frame(body):
    """Mirror the floor-frame body so that, seen from +Z (bracket face), stud is on -Y."""
    return body.mirror("XZ")

def stud_socket(body):
    """Keyed blind hole from the bracket face (z = BODY_T) down STUD_EMBED, plus a vent."""
    z0 = BODY_T - STUD_EMBED
    sock = cq.Workplane("XY").workplane(offset=z0).center(*S_XY).circle(STUD_D / 2).extrude(STUD_EMBED + 1)
    for i in range(STUD_KEYS):
        a = 2 * math.pi * i / STUD_KEYS
        cx, cy = S_XY[0] + math.cos(a) * (STUD_KEY_R - 1.3), S_XY[1] + math.sin(a) * (STUD_KEY_R - 1.3)
        key = (cq.Workplane("XY").workplane(offset=z0 + 1.0).center(cx, cy)
               .rect(2.6, STUD_KEY_W).extrude(STUD_EMBED)
               .rotate((cx, cy, 0), (cx, cy, 1), math.degrees(a)))
        sock = sock.union(key)
    vent = cq.Workplane("XY").center(*S_XY).circle(STUD_VENT_D / 2).extrude(BODY_T + 2).translate((0, 0, -1))
    return body.cut(sock).cut(vent)

def build_foot():
    body, h = build_floor_frame()
    body = add_holes(body, h, None, GUIDE_D, FOOT_SCREW_D, H_D)
    body = stud_socket(body)
    body = to_part_frame(body)
    # ID marking on the floor side, on the solid arm toward E' (the original has its cast
    # number on the floor side too). Reads correctly looking at the floor side, E on the left.
    return _engrave(body, [(ID_TEXT, ID_XY, ID_SIZE)], z_face=0.0, depth=0.6, from_below=True)

def _engrave(body, items, z_face, depth=0.5, size=4.0, from_below=True):
    """Engrave text so it reads correctly when that face is looked at directly."""
    for txt, (x, y), sz in items:
        if from_below:  # face at z=0 looked at from below: plane normal -Z, xDir +X
            pl = cq.Plane(origin=(x, y, z_face), xDir=(1, 0, 0), normal=(0, 0, -1))
        else:
            pl = cq.Plane(origin=(x, y, z_face), xDir=(1, 0, 0), normal=(0, 0, 1))
        t = cq.Workplane(pl).text(txt, sz or size, -depth, combine=False, halign="center", valign="center",
                                  font="DejaVu Sans", kind="bold")
        body = body.cut(t)
    return body

def build_fit_plate(t=3.0):
    """3 mm plate with the v4 hole pattern. Lay it on the broken foot's flat (bracket) face the
    SAME WAY UP as the foot, text up, stud through the big hole; check E, G and the two
    clearance holes. (Flipping it over would mirror the pattern.)"""
    body, h = build_floor_frame(plate_t=t)
    body = add_holes(body, h, stud_d=13.6, guide_d=5.5, foot_d=3.2, h_d=10.0)
    body = to_part_frame(body)
    # in the part frame the floor-frame point (x, y) sits at (x, -y)
    lab = [("E", (8.0, 0.0), 4.5),
           ("S", (S_XY[0] - 12.5, -S_XY[1] + 1.0), 4.5),
           ("G", (G_XY[0] + 7.5, -G_XY[1] - 1.0), 4.5),
           ("v5 FIT  TEXT UP", (48.0, 4.0), 3.0),
           ("SAME WAY UP AS FOOT", (48.0, -1.0), 3.0)]
    return _engrave(body, lab, z_face=t, depth=0.6, from_below=False)

def build_gauge():
    """Hole gauge: test the stud and guide-bar hardware before committing to the full print."""
    sizes = [("11.4", 11.4), ("11.6", 11.6), ("11.8", 11.8), ("12.0", 12.0), ("12.2", 12.2),
             ("13.6", 13.6), ("5.5", 5.5), ("7.0", 7.0)]
    pitch, L, W, T = 17.0, 17.0 * len(sizes) + 4, 26.0, 4.0
    g = cq.Workplane("XY").box(L, W, T, centered=(False, False, False)).edges("|Z").fillet(2)
    items = []
    for i, (lab, d) in enumerate(sizes):
        x = 2 + pitch * (i + 0.5)
        g = g.cut(cq.Workplane("XY").center(x, 9.5).circle(d / 2).extrude(T + 2).translate((0, 0, -1)))
        items.append((lab, (x, 21.5), 3.2))
    for txt, (x, y), sz in items:
        t = cq.Workplane(cq.Plane(origin=(x, y, T), xDir=(1, 0, 0), normal=(0, 0, 1))).text(
            txt, sz, -0.5, combine=False, halign="center", valign="center", font="DejaVu Sans", kind="bold")
        g = g.cut(t)
    return g

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for name, obj in [("eiki_ssl_elevator_foot_v5", build_foot()),
                      ("eiki_ssl_elevator_foot_v5_FIT_TEST_3mm", build_fit_plate()),
                      ("eiki_ssl_stud_guide_HOLE_GAUGE", build_gauge())]:
        cq.exporters.export(obj, f"{out}/{name}.stl", tolerance=0.02, angularTolerance=0.1)
        if name.endswith("_v5"):
            cq.exporters.export(obj, f"{out}/{name}.step")
        bb = obj.val().BoundingBox()
        print(name, "bbox", round(bb.xmin, 1), round(bb.xmax, 1), round(bb.ymin, 1), round(bb.ymax, 1),
              round(bb.zmin, 1), round(bb.zmax, 1), "vol cm3", round(obj.val().Volume() / 1000, 2))
