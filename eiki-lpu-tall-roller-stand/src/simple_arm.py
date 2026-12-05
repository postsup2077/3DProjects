"""All-printed free-standing film guide arm for 16 mm. No screws, nuts or bearings.
Parts: base tray (add loose weight), upright with built-in axle, roller (round bore), wedge key.
Roller centre sits ROLLER_H above the tabletop.
Run: python3 simple_arm.py OUTDIR
"""
import sys
import cadquery as cq

ROLLER_H = 150.0          # tabletop to roller centre
# --- upright (modelled in its print orientation: lying flat, axle in the bed plane) ---
UP_W, UP_T = 24.0, 14.0   # upright section: width (along the axle) x thickness (film direction)
AX_D = 12.0
AX_C = 4.25               # axle centre above the bed face: gives a 45 deg start, one flat only
AX_T = AX_C + AX_D / 2    # v2: full round on top, single flat on the bed side
SHOULDER = 1.5            # keeps the roller lip off the upright
PLAY = 0.7                # roller end float
SLOT = (3.3, 5.2)         # key slot (along axle, across axle)
TIP = 4.5
# --- base ---
BASE = (160.0, 100.0, 4.0)
FLOOR = 2.0               # socket floor
SOCKET_D = 28.0           # socket depth
SOCKET_CLR = 0.20         # per side; crush ribs take up the slack
RIB = 0.35
RIB_W = 1.2
BOSS_WALL = 6.0
TRAY_H, TRAY_T = 18.0, 2.0
# --- roller: same film geometry as the one-piece keyed roller, round bore ---
CH_W, LIP_T = 16.30, 1.40
DRUM_D, LIP_D = 40.0, 48.0
LAND_W, RELIEF = 1.8, 0.35
GROOVE = (0.4, 0.3)
SH, FLARE, RIM = 0.30, 2.6, 0.2
BORE_D = 12.40
ROLLER_W = LIP_T + CH_W + FLARE + RIM

def upright():
    L = ROLLER_H - FLOOR + UP_W / 2 - 2          # bottom sits on the socket floor
    bc = ROLLER_H - FLOOR                        # axle centre along the upright
    u = cq.Workplane("XY").box(UP_W, L, UP_T, centered=False)
    u = u.edges("|Z").edges(">Y").edges("<X").fillet(5.0)   # only the corner away from the axle
    u = u.faces("<Y").chamfer(0.8)               # lead-in on the tenon
    sh = cq.Workplane("XY").box(SHOULDER, 16, AX_T, centered=False).translate((UP_W, bc - 8, 0))
    ax_len = ROLLER_W + PLAY + SLOT[0] + TIP
    ax = (cq.Workplane("YZ").workplane(offset=UP_W + SHOULDER).center(bc, AX_C)
          .circle(AX_D / 2).extrude(ax_len).faces(">X").chamfer(0.8))
    ax = ax.intersect(cq.Workplane("XY").box(200, 400, AX_T, centered=False).translate((0, -100, 0)))
    s0 = UP_W + SHOULDER + ROLLER_W + PLAY
    slot = cq.Workplane("XY").box(SLOT[0], SLOT[1], AX_T + 2, centered=False).translate((s0, bc - SLOT[1] / 2, -1))
    return u.union(sh).union(ax).cut(slot)

def base():
    bx, by, bt = BASE
    cx, y0 = bx / 2, 10.0                         # upright occupies y0..y0+UP_W
    b = cq.Workplane("XY").box(bx, by, bt, centered=False).edges("|Z").fillet(6)
    wall = (cq.Workplane("XY").box(bx, by, TRAY_H, centered=False).edges("|Z").fillet(6)
            .cut(cq.Workplane("XY").box(bx - 2 * TRAY_T, by - 2 * TRAY_T, TRAY_H + 2, centered=False)
                 .translate((TRAY_T, TRAY_T, -1)).edges("|Z").fillet(4)))
    sx, sy = UP_T + 2 * SOCKET_CLR, UP_W + 2 * SOCKET_CLR
    top = FLOOR + SOCKET_D
    boss = (cq.Workplane("XY").box(sx + 2 * BOSS_WALL, sy + 2 * BOSS_WALL, top, centered=False)
            .translate((cx - sx / 2 - BOSS_WALL, y0 - SOCKET_CLR - BOSS_WALL, 0)).edges("|Z").fillet(3))
    sock = (cq.Workplane("XY").box(sx, sy, SOCKET_D + 1, centered=False)
            .translate((cx - sx / 2, y0 - SOCKET_CLR, FLOOR)))
    b = b.union(wall).union(boss).cut(sock)
    # lead-in chamfer at the socket mouth
    b = b.cut(cq.Workplane("XY").workplane(offset=top - 1.0).center(cx, y0 + UP_W / 2).rect(sx, sy)
              .workplane(offset=1.01).rect(sx + 2, sy + 2).loft())
    # crush ribs (stop 4 mm below the mouth)
    rh = SOCKET_D - 4
    for yy in (y0 + 6, y0 + UP_W - 6):
        for xx in (cx - sx / 2, cx + sx / 2 - RIB):
            b = b.union(cq.Workplane("XY").box(RIB, RIB_W, rh, centered=False).translate((xx, yy - RIB_W / 2, FLOOR)))
    for yy in (y0 - SOCKET_CLR, y0 + UP_W + SOCKET_CLR - RIB):
        b = b.union(cq.Workplane("XY").box(RIB_W, RIB, rh, centered=False).translate((cx - RIB_W / 2, yy, FLOOR)))
    return b

def fit_test():
    """Top 14 mm of the base socket. Print this first and try the upright's foot in it."""
    full = base()
    cut = cq.Workplane("XY").box(60, 40, 14, centered=False).translate((BASE[0] / 2 - 30, 3, FLOOR + SOCKET_D - 14))
    return full.intersect(cut)

def roller():
    R, RL = DRUM_D / 2, LIP_D / 2
    z1, z2 = LIP_T, LIP_T + CH_W
    rf = R + SH + FLARE
    rb = BORE_D / 2
    pts = [(rb + 0.6, 0), (RL - 0.4, 0), (RL, 0.4), (RL, z1),
           (R - GROOVE[1], z1), (R - GROOVE[1], z1 + GROOVE[0]), (R, z1 + GROOVE[0]),
           (R, z1 + LAND_W), (R - RELIEF, z1 + LAND_W + RELIEF),
           (R - RELIEF, z2 - LAND_W), (R, z2 - LAND_W), (R, z2), (R + SH, z2),
           (rf, z2 + FLARE), (rf, ROLLER_W), (rb + 0.6, ROLLER_W), (rb, ROLLER_W - 0.6), (rb, 0.6)]
    return cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))

def key():
    k = cq.Workplane("XY").polyline([(0, -2.0), (36, -3.2), (36, -5.5), (40, -5.5), (40, 5.5), (36, 5.5), (36, 3.2), (0, 2.0)]).close().extrude(3.0)
    return k.edges("|Z").fillet(0.6)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for n, s in (("arm_0_socket_fit_test", fit_test()), ("arm_1_base_tray_v2", base()), ("arm_2_upright_with_axle_v2", upright()),
                 ("arm_3_roller_round_bore", roller()), ("arm_4_wedge_key_v2", key())):
        cq.exporters.export(s, f"{out}/{n}.stl", tolerance=0.01, angularTolerance=0.05)
        cq.exporters.export(s, f"{out}/{n}.step")
