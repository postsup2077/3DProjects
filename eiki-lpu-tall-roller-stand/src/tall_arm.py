"""TALL all-printed free-standing film guide arm (roller centre ~450 mm). No screws, nuts or bearings.
Upright is two sections joined by a printed sleeve; same 24 x 14 foot and socket fit as simple_arm.py.
Roller and wedge key are unchanged from simple_arm.py (arm_3_roller_round_bore, arm_4_wedge_key_v2).
Run: python3 tall_arm.py OUTDIR
"""
import sys
import cadquery as cq
import simple_arm as A

ROLLER_H = 450.0
UP_W, FOOT_T = A.UP_W, A.UP_T      # 24 x 14 foot / tenon (the fit already tested)
BODY_T = 26.0                      # thicker body for stiffness at this height
FOOT_L = A.SOCKET_D + 0.5          # foot bottoms out in the base socket
TEN_L = 37.8                       # tenon into the sleeve
SLEEVE_L, SLEEVE_WALL = 76.0, 5.0
BASE = (240.0, 130.0, 5.0)
TOP = 10.0                         # upright above the axle centre

TOTAL = ROLLER_H - A.FLOOR + TOP   # floor of socket to top of upright
L1 = round((TOTAL - (SLEEVE_L - 2 * TEN_L)) / 2 + 0.2, 1)
L2 = TOTAL - (SLEEVE_L - 2 * TEN_L) - L1

def _tenon(b0, length, lead_at):
    t = cq.Workplane("XY").box(UP_W, length, FOOT_T, centered=False).translate((0, b0, 0))
    return t.faces(lead_at).chamfer(0.8)

def lower():
    body = cq.Workplane("XY").box(UP_W, L1 - FOOT_L - TEN_L, BODY_T, centered=False).translate((0, FOOT_L, 0))
    return body.union(_tenon(0, FOOT_L, "<Y")).union(_tenon(L1 - TEN_L, TEN_L, ">Y"))

def upper():
    bc = L2 - TOP
    body = cq.Workplane("XY").box(UP_W, L2 - TEN_L, BODY_T, centered=False).translate((0, TEN_L, 0))
    body = body.edges("|Z").edges(">Y").edges("<X").fillet(5.0)
    u = body.union(_tenon(0, TEN_L, "<Y"))
    sh = cq.Workplane("XY").box(A.SHOULDER, 16, A.AX_T, centered=False).translate((UP_W, bc - 8, 0))
    ax_len = A.ROLLER_W + A.PLAY + A.SLOT[0] + A.TIP
    ax = (cq.Workplane("YZ").workplane(offset=UP_W + A.SHOULDER).center(bc, A.AX_C)
          .circle(A.AX_D / 2).extrude(ax_len).faces(">X").chamfer(0.8))
    ax = ax.intersect(cq.Workplane("XY").box(200, 400, A.AX_T, centered=False).translate((0, bc - 200, 0)))
    s0 = UP_W + A.SHOULDER + A.ROLLER_W + A.PLAY
    slot = cq.Workplane("XY").box(A.SLOT[0], A.SLOT[1], A.AX_T + 2, centered=False).translate((s0, bc - A.SLOT[1] / 2, -1))
    return u.union(sh).union(ax).cut(slot)

def _socket_features(b, cx, y0, z0, depth, both_ends=False):
    """Cut a FOOT socket (x = thickness, y = width) with mouth chamfer(s) and add crush ribs."""
    sx, sy = FOOT_T + 2 * A.SOCKET_CLR, UP_W + 2 * A.SOCKET_CLR
    b = b.cut(cq.Workplane("XY").box(sx, sy, depth, centered=False).translate((cx - sx / 2, y0 - A.SOCKET_CLR, z0)))
    top = z0 + depth
    b = b.cut(cq.Workplane("XY").workplane(offset=top - 1.0).center(cx, y0 + UP_W / 2).rect(sx, sy)
              .workplane(offset=1.01).rect(sx + 2, sy + 2).loft())
    r0, rh = z0, depth - 4
    if both_ends:
        b = b.cut(cq.Workplane("XY").workplane(offset=z0 - 0.01).center(cx, y0 + UP_W / 2).rect(sx + 2, sy + 2)
                  .workplane(offset=1.01).rect(sx, sy).loft())
        r0, rh = z0 + 4, depth - 8
    for yy in (y0 + 6, y0 + UP_W - 6):
        for xx in (cx - sx / 2, cx + sx / 2 - A.RIB):
            b = b.union(cq.Workplane("XY").box(A.RIB, A.RIB_W, rh, centered=False).translate((xx, yy - A.RIB_W / 2, r0)))
    for yy in (y0 - A.SOCKET_CLR, y0 + UP_W + A.SOCKET_CLR - A.RIB):
        b = b.union(cq.Workplane("XY").box(A.RIB_W, A.RIB, rh, centered=False).translate((cx - A.RIB_W / 2, yy, r0)))
    return b

def sleeve():
    sx, sy = FOOT_T + 2 * A.SOCKET_CLR, UP_W + 2 * A.SOCKET_CLR
    s = (cq.Workplane("XY").box(sx + 2 * SLEEVE_WALL, sy + 2 * SLEEVE_WALL, SLEEVE_L, centered=False)
         .translate((-sx / 2 - SLEEVE_WALL, -A.SOCKET_CLR - SLEEVE_WALL, 0)).edges("|Z").fillet(3))
    return _socket_features(s, 0, 0, 0, SLEEVE_L, both_ends=True)

def base():
    bx, by, bt = BASE
    cx, y0 = bx / 2, 10.0
    b = cq.Workplane("XY").box(bx, by, bt, centered=False).edges("|Z").fillet(6)
    wall = (cq.Workplane("XY").box(bx, by, A.TRAY_H, centered=False).edges("|Z").fillet(6)
            .cut(cq.Workplane("XY").box(bx - 2 * A.TRAY_T, by - 2 * A.TRAY_T, A.TRAY_H + 2, centered=False)
                 .translate((A.TRAY_T, A.TRAY_T, -1)).edges("|Z").fillet(4)))
    sx, sy = FOOT_T + 2 * A.SOCKET_CLR, UP_W + 2 * A.SOCKET_CLR
    top = A.FLOOR + A.SOCKET_D
    boss = (cq.Workplane("XY").box(sx + 2 * A.BOSS_WALL, sy + 2 * A.BOSS_WALL, top, centered=False)
            .translate((cx - sx / 2 - A.BOSS_WALL, y0 - A.SOCKET_CLR - A.BOSS_WALL, 0)).edges("|Z").fillet(3))
    # stiffening ribs along the film direction, from the boss out to the tray walls
    rib = cq.Workplane("XY").box(bx - 2, 4, A.TRAY_H, centered=False).translate((1, y0 + UP_W / 2 - 2, 0))
    # buttresses up the boss
    gus = (cq.Workplane("XZ").polyline([(cx - 45, A.TRAY_H), (cx - 8, top), (cx + 8, top), (cx + 45, A.TRAY_H), (cx + 45, 0), (cx - 45, 0)])
           .close().extrude(-4).translate((0, y0 + UP_W / 2 - 2, 0)))
    b = b.union(wall).union(rib).union(gus).union(boss)
    return _socket_features(b, cx, y0, A.FLOOR, A.SOCKET_D)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    print("lower", L1, "upper", round(L2, 1), "total", TOTAL)
    for n, s in (("tall_1_base_tray", base()), ("tall_2_upright_lower", lower()), ("tall_3_upright_upper_with_axle", upper()),
                 ("tall_4_joint_sleeve", sleeve())):
        cq.exporters.export(s, f"{out}/{n}.stl", tolerance=0.01, angularTolerance=0.05)
        cq.exporters.export(s, f"{out}/{n}.step")
