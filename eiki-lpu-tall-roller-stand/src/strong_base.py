"""Reinforced base for the TALL film guide roller stand (replaces tall_1_base_tray).
The original base grips only the 24 x 14 foot for 28 mm. This one adds a tower that also grips
the 24 x 26 body of the lower upright, 88 mm in total, with buttresses on all four sides and a
wider tray. The printed upright, sleeve, roller and key are reused unchanged.
The upright only fits one way round: axle pointing toward the long side of the tray.
Run: python3 strong_base.py OUTDIR
"""
import sys
import cadquery as cq
import simple_arm as A
import tall_arm as T

BASE = (240.0, 160.0, 5.0)
COLLAR_H = 60.0                 # extra grip on the upright body above the foot socket
TOWER_WALL = 7.0
GUS_T = 5.0                     # buttress thickness
Y0 = 56.0                       # upright occupies Y0..Y0+24
CLR, RIB, RIB_W = A.SOCKET_CLR, A.RIB, A.RIB_W
COLLAR_RIB_H = 30.0             # crush ribs only in the top of the collar, for an easier push

CX = BASE[0] / 2
SHELF = A.FLOOR + A.SOCKET_D    # top of the foot socket, where the pocket widens for the body
TOP = SHELF + COLLAR_H
# pocket extents (x = film direction, y = along the axle)
X0, X1_FOOT, X1_BODY = CX - T.FOOT_T / 2 - CLR, CX + T.FOOT_T / 2 + CLR, CX - T.FOOT_T / 2 + T.BODY_T + CLR
YA, YB = Y0 - CLR, Y0 + T.UP_W + CLR

def _box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))

def _tower_and_ribs(b):
    tx0, tx1, ty0, ty1 = X0 - TOWER_WALL, X1_BODY + TOWER_WALL, YA - TOWER_WALL, YB + TOWER_WALL
    b = b.union(_box(tx0, tx1, ty0, ty1, 0, TOP).edges("|Z").fillet(4))
    b = b.cut(_box(X0, X1_FOOT, YA, YB, A.FLOOR, SHELF + 0.01))          # foot socket
    b = b.cut(_box(X0, X1_BODY, YA, YB, SHELF, TOP + 1))                  # body collar
    mx, my = (X0 + X1_BODY) / 2, (YA + YB) / 2
    b = b.cut(cq.Workplane("XY").workplane(offset=TOP - 1.2).center(mx, my).rect(X1_BODY - X0, YB - YA)
              .workplane(offset=1.21).rect(X1_BODY - X0 + 2.4, YB - YA + 2.4).loft())
    # foot ribs (same pattern as the tested socket)
    rh = A.SOCKET_D - 4
    for yy in (Y0 + 6, Y0 + T.UP_W - 6):
        for xx in (X0, X1_FOOT - RIB):
            b = b.union(_box(xx, xx + RIB, yy - RIB_W / 2, yy + RIB_W / 2, A.FLOOR, A.FLOOR + rh))
    fx = (X0 + X1_FOOT) / 2
    for yy in (YA, YB - RIB):
        b = b.union(_box(fx - RIB_W / 2, fx + RIB_W / 2, yy, yy + RIB, A.FLOOR, A.FLOOR + rh))
    # collar ribs, top band only
    z0, z1 = TOP - 4 - COLLAR_RIB_H, TOP - 4
    for yy in (Y0 + 6, Y0 + T.UP_W - 6):
        for xx in (X0, X1_BODY - RIB):
            b = b.union(_box(xx, xx + RIB, yy - RIB_W / 2, yy + RIB_W / 2, z0, z1))
    for xx in (X0 + 7, X1_BODY - 7):
        for yy in (YA, YB - RIB):
            b = b.union(_box(xx - RIB_W / 2, xx + RIB_W / 2, yy, yy + RIB, z0, z1))
    return b

def base():
    bx, by, bt = BASE
    tx0, tx1, ty0, ty1 = X0 - TOWER_WALL, X1_BODY + TOWER_WALL, YA - TOWER_WALL, YB + TOWER_WALL
    mx, my = (tx0 + tx1) / 2, (ty0 + ty1) / 2
    b = cq.Workplane("XY").box(bx, by, bt, centered=False).edges("|Z").fillet(6)
    wall = (cq.Workplane("XY").box(bx, by, A.TRAY_H, centered=False).edges("|Z").fillet(6)
            .cut(cq.Workplane("XY").box(bx - 2 * A.TRAY_T, by - 2 * A.TRAY_T, A.TRAY_H + 2, centered=False)
                 .translate((A.TRAY_T, A.TRAY_T, -1)).edges("|Z").fillet(4)))
    b = b.union(wall)
    gz = TOP - 6
    # buttresses along the film direction (x), out to the tray walls
    gx = (cq.Workplane("XZ").polyline([(1, 0), (1, A.TRAY_H), (tx0 + 1, gz), (tx1 - 1, gz), (bx - 1, A.TRAY_H), (bx - 1, 0)])
          .close().extrude(-GUS_T).translate((0, my - GUS_T / 2, 0)))
    # buttresses across (y)
    gy = (cq.Workplane("YZ").polyline([(1, 0), (1, A.TRAY_H), (ty0 + 1, gz), (ty1 - 1, gz), (by - 1, A.TRAY_H), (by - 1, 0)])
          .close().extrude(GUS_T).translate((mx - GUS_T / 2, 0, 0)))
    b = b.union(gx).union(gy)
    return _tower_and_ribs(b)

def collar_fit_test():
    """Top 16 mm of the tower. Print first and push it over the BODY of the lower upright."""
    tx0, tx1, ty0, ty1 = X0 - TOWER_WALL, X1_BODY + TOWER_WALL, YA - TOWER_WALL, YB + TOWER_WALL
    blank = _box(tx0, tx1, ty0, ty1, 0, TOP).edges("|Z").fillet(4)
    full = _tower_and_ribs(blank)
    return full.intersect(_box(tx0 - 1, tx1 + 1, ty0 - 1, ty1 + 1, TOP - 16, TOP + 1))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for n, s in (("tall_1_base_tray_REINFORCED", base()), ("collar_fit_test", collar_fit_test())):
        cq.exporters.export(s, f"{out}/{n}.stl", tolerance=0.01, angularTolerance=0.05)
        cq.exporters.export(s, f"{out}/{n}.step")
