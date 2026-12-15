"""
Apple IIc internal 5.25" drive: door lever (cap + tongue + stop ears + pivot pins), one printable part.
Parametric CadQuery model, v14 (reverse engineered from a traced cap profile, JON.DXF, plus caliper
readings and photos of one original part).

Run:  python3 apple_iic_door_lever.py out      (writes STEP, STL and 3MF into ./out, which must exist)

Units: mm.  Axes:
  X = along the pivot-pin axis (part is symmetric about X=0, except the tip groove)
  Y = depth, 0 at the outside of the face, + toward the inside of the drive
  Z = height, 0 at the pivot-pin edge of the face, + toward the far (rounded) edge

Source tags:  [DXF] straight from JON.DXF   [CAL] caliper display in a photo
              [RUL] ruler photo, +/-0.5     [PHOTO] scaled from a photo, +/-0.5 to 1
              [EST] estimate, check on the first print
"""
import math
import cadquery as cq
from shapely.geometry import Polygon, box

VERSION = "v14"
# ----------------------------------------------------------------- cap cross-section
FACE_H      = 21.61    # [CAL] overall height 21.52 measured (DXF drew 22.03)
LIP_END_Y   = 8.70     # [CAL+DXF] 7.07 across the pin-edge block, read from the 15 deg chamfer (+1.6); DXF drew 9.09.
                       # The pin, ears and every tongue feature are placed from this edge (offsets below), so this
                       # one number slides the whole pattern relative to the face. 7.07 is the other possible reading.
FLANGE_D    = 9.779    # [DXF] depth of the top flange (inside depth 7.65 [CAL] + wall)
R_TOP       = 1.524    # [DXF] top outer corner radius
CREASE_Z    = 6.79     # [DXF] height of the styling step above the pin edge (scaled to FACE_H)
CREASE_STEP = 0.254    # [DXF]
R_BOT       = 0.762    # [DXF] bottom corner radius
SLOPE_DEG   = 15.0     # [DXF] lower chamfer and return-lip angle
CHAMFER_L   = 6.35     # [DXF]
CAP_W       = 43.6     # [CAL] 43.27 at the flange to 43.84 at the pin edge
WALL        = 2.19     # [CAL] face / flange / lip wall
END_WALL    = 1.44     # [CAL] end-wall thickness (inside width 40.73)
END_R       = 1.5      # [PHOTO] plan-view corner rounding at the cap ends

# ----------------------------------------------------------------- pivot pins (printed in one piece)
PIN_D       = 1.95     # [CAL] 1.97 / 1.95 / 1.92
PRINT_PINS  = True     # False: blind holes for 2 mm steel pins instead
PIN_SPAN    = 50.25    # [CAL] pin tip to pin tip
PIN_TIP_CH  = 0.3
PIN_ROOT_R  = 0.4      # small cone at the pin root
PIN_CLEAR   = 0.10
PIN_BACK    = 2.6      # [PHOTO] pin axis sits 2.3 to 2.8 in front of the lip end
PIN_Y       = LIP_END_Y - PIN_BACK
PIN_Z       = 2.30     # [RUL] 2 to 2.5 above the pin edge; mid-thickness of the lip
PIN_DEPTH   = 6.0
BOSS_D      = 4.4      # [EST]
BOSS_LEN    = 4.5      # [EST]

# ----------------------------------------------------------------- stop ears
EAR_SPAN    = 49.54    # [CAL] outside to outside
EAR_W       = 5.75     # [CAL] 5.79 / 5.72 / 5.75
EAR_LEN     = 5.3      # [PHOTO] 5.0 to 5.9 behind the lip end (5.84 [CAL] is probably this length)
EAR_Y1      = LIP_END_Y + EAR_LEN
EAR_T       = 2.63     # [CAL]

# ----------------------------------------------------------------- tongue
TONGUE_Z0   = 0.118 + (LIP_END_Y - 2.831) * math.tan(math.radians(SLOPE_DEG))   # back face = end of the lip
TIP_T       = 2.83     # [CAL] full thickness
RAIL_T      = 0.94     # [CAL] 0.94 / 0.95 / 0.93 side rail thickness
RAIL_Z      = 0.945    # [CAL] 1.87 face to far side of rail -> rail is the middle third
BODY_W      = 21.7     # [PHOTO] 21.7 / 21.9 both faces; metal opening is 22.04 [CAL]
RAIL_W      = 23.6     # [CAL] 23.71 / 23.46 across the rails
TONGUE_NARR = 16.0     # [CAL]
BODY_Y0     = LIP_END_Y - 3.5   # root buried in the lip
STEP_OFF    = 26.4     # [RUL/PHOTO] lip end to shoulder, 26.1 to 26.6
STEP_Y      = LIP_END_Y + STEP_OFF
TIP_OFF     = 38.7     # [RUL/PHOTO] lip end to tip, 38.2 to 38.8
TONGUE_END  = LIP_END_Y + TIP_OFF
PLAN_R      = 0.6      # [PHOTO] plan corner radii
WIN_W       = 8.0      # [CAL] 7.96 / 7.90 / 8.04
WIN_OFF     = 10.5     # [RUL/PHOTO] lip end to slot start, 10.2 to 10.6
WIN_Y0      = LIP_END_Y + WIN_OFF
END_BAR     = 3.8      # [RUL] bar left at the tip
HOLE_OFF    = 7.0      # [PHOTO] lip end to keyhole centre, 6.7 to 7.1
HOLE_Y      = LIP_END_Y + HOLE_OFF
HOLE_D      = 3.3      # [PHOTO] 3.1 to 3.4
KEY_W       = 1.0      # [PHOTO] tooth on the cap side of the keyhole, leaf-side layer only
KEY_GAP     = 2.05     # [CAL] clear gap past the tooth
TAB_W       = 2.0      # [RUL]
TAB_L       = 4.2      # [RUL] 4.0 to 4.5
TAB_T       = 1.07     # [CAL]
POCKET_X0   = -1.80    # [PHOTO] spring-seat recess in the tip bar (leaf side)
POCKET_X1   = 1.35
POCKET_DEPTH = 1.0     # [EST]
GROOVE_X1   = 2.05     # [PHOTO] 0.7 wide groove beside the recess, blind (nothing shows on the back)
GROOVE_DEPTH = 1.8     # [EST]

# ----------------------------------------------------------------- helpers
def arc(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def cap_outer_yz():
    """Outer skin of the cap in (Y, Z), from the flange rear edge round to the lip end."""
    s = math.radians(SLOPE_DEG)
    pts = [(FLANGE_D, FACE_H)]
    pts += arc(R_TOP, FACE_H - R_TOP, R_TOP, 90, 180)
    pts += [(0.0, CREASE_Z), (CREASE_STEP, CREASE_Z)]
    p5 = (CREASE_STEP + CHAMFER_L * math.sin(s), CREASE_Z - CHAMFER_L * math.cos(s))
    c = (p5[0] + R_BOT * math.cos(s), p5[1] + R_BOT * math.sin(s))
    pts += arc(c[0], c[1], R_BOT, 180 + SLOPE_DEG, 270 + SLOPE_DEG)
    p6 = pts[-1]
    lip = (LIP_END_Y - p6[0]) / math.cos(s)
    pts += [(p6[0] + lip * math.cos(s), p6[1] + lip * math.sin(s))]
    return pts

def cap_sections():
    outer = cap_outer_yz()
    closed = Polygon(outer + [(30.0, outer[-1][1]), (30.0, FACE_H)])
    solid = closed.intersection(box(-1, -1, FLANGE_D, FACE_H + 1))
    cavity = closed.buffer(-WALL, join_style=2).intersection(box(-1, -1, FLANGE_D + 1, FACE_H + 1))
    return solid, cavity, closed

def extrude_yz(poly, x0, x1):
    pts = list(poly.exterior.coords)[:-1]
    return cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0).translate((x0, 0, 0))

def rect(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

def vfillet(solid, r, ymin, ymax):
    """Fillet the vertical (|Z) edges whose midpoint lies in ymin..ymax; keep the solid if OCC refuses."""
    try:
        sel = [e for e in solid.edges("|Z").vals() if ymin <= e.Center().y <= ymax]
        if not sel:
            return solid
        out = solid.newObject(sel).fillet(r)
        return out if out.val().isValid() else solid
    except Exception:
        return solid

# ----------------------------------------------------------------- build
def cap_outer_solid(x0, x1):
    """Filled cap section (outer skin closed along the lip line and the flange rear edge) with true arcs."""
    s = math.radians(SLOPE_DEG)
    p5 = (CREASE_STEP + CHAMFER_L * math.sin(s), CREASE_Z - CHAMFER_L * math.cos(s))
    c = (p5[0] + R_BOT * math.cos(s), p5[1] + R_BOT * math.sin(s))
    am = math.radians(225 + SLOPE_DEG)
    pm = (c[0] + R_BOT * math.cos(am), c[1] + R_BOT * math.sin(am))
    p6 = (c[0] + R_BOT * math.sin(s), c[1] - R_BOT * math.cos(s))
    lip = (LIP_END_Y, p6[1] + (LIP_END_Y - p6[0]) * math.tan(s))
    k = R_TOP * (1 - math.sqrt(0.5))
    w = (cq.Workplane("YZ").moveTo(FLANGE_D, FACE_H).lineTo(R_TOP, FACE_H)
         .threePointArc((k, FACE_H - k), (0, FACE_H - R_TOP))
         .lineTo(0, CREASE_Z).lineTo(CREASE_STEP, CREASE_Z).lineTo(*p5)
         .threePointArc(pm, p6).lineTo(*lip).lineTo(FLANGE_D, lip[1]).close())
    return w.extrude(x1 - x0).translate((x0, 0, 0))

def make_cap():
    solid, cavity, closed = cap_sections()
    h = CAP_W / 2
    cap = cap_outer_solid(-h, h)
    plan = (cq.Workplane("XY").box(CAP_W, 60, FACE_H + 2, centered=False).translate((-h, 0, -1))
            .edges("|Z and <Y").fillet(END_R))
    cap = cap.intersect(plan)
    cap = cap.cut(extrude_yz(cavity, -h + END_WALL, h - END_WALL))
    # lip and end walls stop at LIP_END_Y; only the top flange runs back to FLANGE_D
    cap = cap.cut(rect(-h - 1, h + 1, LIP_END_Y, FLANGE_D + 1, -1, FACE_H - WALL))
    return cap, closed

def make_tongue():
    z0, zt = TONGUE_Z0, TONGUE_Z0 + TIP_T
    body = rect(-BODY_W / 2, BODY_W / 2, BODY_Y0, STEP_Y, z0, zt)
    body = body.union(rect(-TONGUE_NARR / 2, TONGUE_NARR / 2, STEP_Y - 0.01, TONGUE_END, z0, zt))
    body = vfillet(body, PLAN_R, STEP_Y - 0.5, TONGUE_END + 0.5)
    rail = rect(-RAIL_W / 2, RAIL_W / 2, LIP_END_Y, STEP_Y, z0 + RAIL_Z, z0 + RAIL_Z + RAIL_T)
    t = body.union(rail)
    slot = rect(-WIN_W / 2, WIN_W / 2, WIN_Y0, TONGUE_END - END_BAR, z0 - 1, zt + 1).edges("|Z").fillet(PLAN_R)
    t = t.cut(slot)
    t = t.cut(cq.Workplane("XY").circle(HOLE_D / 2).extrude(TIP_T + 2).translate((0, HOLE_Y, z0 - 1)))
    # keyhole tooth: leaf-side layer, on the cap side of the hole
    ky0 = HOLE_Y - HOLE_D / 2
    tooth = rect(-KEY_W / 2, KEY_W / 2, ky0 - 0.3, ky0 + (HOLE_D - KEY_GAP), zt - RAIL_T, zt)
    t = t.union(tooth)
    # spring guide tab at the cap end of the slot, flush with the leaf-side face
    t = t.union(rect(-TAB_W / 2, TAB_W / 2, WIN_Y0 - 0.3, WIN_Y0 + TAB_L, zt - TAB_T, zt))
    # tip bar: spring-seat recess and blind groove, both from the leaf side, open to the tip end
    yb = TONGUE_END - END_BAR
    t = t.cut(rect(POCKET_X0, POCKET_X1, yb - 0.7, TONGUE_END + 1, zt - POCKET_DEPTH, zt + 1))
    t = t.cut(rect(POCKET_X1, GROOVE_X1, yb - 0.7, TONGUE_END + 1, zt - GROOVE_DEPTH, zt + 1))
    return t

def make_part():
    cap, closed = make_cap()
    h = CAP_W / 2
    z0 = TONGUE_Z0
    part = cap.union(make_tongue())
    inside = cap_outer_solid(-h, h).union(rect(-h, h, FLANGE_D - 0.01, 30, TONGUE_Z0, FACE_H))
    for sgn in (-1, 1):
        xo, xi = sgn * EAR_SPAN / 2, sgn * (EAR_SPAN / 2 - EAR_W)
        xa, xb = sorted((xo, xi))
        part = part.union(rect(xa, xb, LIP_END_Y - 0.01, EAR_Y1, z0, z0 + EAR_T))          # ear
        sa, sb = sorted((xi, sgn * h))
        part = part.union(rect(sa, sb, BODY_Y0, EAR_Y1, z0, z0 + EAR_T))                   # root rib inside the cap end
        boss = (cq.Workplane("YZ").center(PIN_Y, PIN_Z).circle(BOSS_D / 2).extrude(BOSS_LEN)
                .translate((h - BOSS_LEN if sgn > 0 else -h, 0, 0)))
        boss = boss.intersect(inside).cut(rect(-h - 1, h + 1, LIP_END_Y, 40, -5, 30))
        part = part.union(boss)
        if PRINT_PINS:
            x_in, x_out = h - BOSS_LEN, PIN_SPAN / 2
            pin = cq.Workplane("YZ").center(PIN_Y, PIN_Z).circle(PIN_D / 2).extrude(x_out - x_in)
            pin = pin.translate((x_in, 0, 0)).faces(">X").chamfer(PIN_TIP_CH)
            cone = cq.Workplane("XY").add(cq.Solid.makeCone(PIN_D / 2 + PIN_ROOT_R, PIN_D / 2, PIN_ROOT_R,
                                                             cq.Vector(h, PIN_Y, PIN_Z), cq.Vector(1, 0, 0)))
            pin = pin.union(cone)
            if sgn < 0:
                pin = pin.mirror("YZ")
            part = part.union(pin)
        else:
            hole = (cq.Workplane("YZ").center(PIN_Y, PIN_Z).circle((PIN_D + PIN_CLEAR) / 2).extrude(PIN_DEPTH + 5)
                    .translate((h - PIN_DEPTH if sgn > 0 else -h - 5, 0, 0)))
            part = part.cut(hole)
    return part.clean()

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    part = make_part()
    name = f"{out}/apple_iic_door_lever"
    cq.exporters.export(part, name + ".step")
    cq.exporters.export(part, name + ".stl", tolerance=0.01, angularTolerance=0.1)
    cq.exporters.export(part, name + ".3mf", tolerance=0.01, angularTolerance=0.1)
    bb = part.val().BoundingBox()
    print("valid:", part.val().isValid(), "solids:", part.solids().size(),
          "bbox %.2f x %.2f x %.2f" % (bb.xlen, bb.ylen, bb.zlen), "vol %.0f mm3" % part.val().Volume(),
          "z0 %.3f" % TONGUE_Z0)
