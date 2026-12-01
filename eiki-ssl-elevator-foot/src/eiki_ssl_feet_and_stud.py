"""Eiki SSL-0 elevator foot hardware, parametric CadQuery.
  * Rubber foot 321-20141 (x2), to print in TPU 95A
  * Backup elevator stud: Tr12x3 single-start right-hand trapezoidal rod, to print in PETG
  * Short thread test piece to check the printed thread against the knob first
Run: python3 eiki_ssl_feet_and_stud.py OUTDIR
"""
import math, sys
import cadquery as cq
from threadlib import trap_thread_rod

# ---------------- rubber foot (from the side and floor photos; check against yours) --------
FOOT_D_TOP   = 20.0   # against the casting
FOOT_D_BOT   = 19.2   # floor contact (slight taper, as in the photos)
FOOT_H       = 11.5
FOOT_FILLET  = 1.5    # floor-side outer edge
CB_D         = 10.0   # counterbore from the floor side for the screw head + WA-35 washer
CB_DEPTH     = 7.5    # leaves a 4.0 mm web under the screw head
SCREW_D      = 3.8    # clearance for the original M3.5 x 10 screw

# ---------------- stud ------------------------------------------------------------------
PITCH        = 3.0    # CHECK: 10 crests should span 30.0 mm (31.75 would mean 8 TPI)
D_MAJOR      = 11.2   # original measures 11.38; 0.18 less for printed-thread clearance in the knob
DEPTH        = 1.6    # thread depth, minor dia = 8.0
STUD_L       = 116.0  # 9 mm in the v5 socket + ~107 mm sticking out, like the original
TEST_L       = 20.0

def rubber_foot():
    prof = (cq.Workplane("XZ").polyline([(0, 0), (FOOT_D_BOT / 2, 0), (FOOT_D_TOP / 2, FOOT_H), (0, FOOT_H)]).close()
            .revolve(360, (0, 0, 0), (0, 1, 0)))
    f = prof.faces("<Z").edges().fillet(FOOT_FILLET)
    f = f.cut(cq.Workplane("XY").circle(CB_D / 2).extrude(CB_DEPTH))
    f = f.cut(cq.Workplane("XY").circle(SCREW_D / 2).extrude(FOOT_H + 1))
    try:
        f = f.faces("<Z").edges(cq.selectors.RadiusNthSelector(1)).chamfer(0.5)
    except Exception:
        pass
    return f  # use orientation: z=0 on the floor, z=FOOT_H against the casting

def for_print(solid, height):
    """Flip so the flat casting-side face is on the bed."""
    return solid.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, height))

def stud():
    return trap_thread_rod(STUD_L, P=PITCH, d_major=D_MAJOR, depth=DEPTH, crest_w=1.0)

def thread_test():
    rod = trap_thread_rod(TEST_L, P=PITCH, d_major=D_MAJOR, depth=DEPTH, crest_w=1.0).translate((0, 0, 8))
    grip = cq.Workplane("XY").polygon(6, 20.0).extrude(8).edges("|Z").fillet(1.5)
    t = grip.union(rod)
    label = cq.Workplane(cq.Plane(origin=(0, 0, 0), xDir=(1, 0, 0), normal=(0, 0, -1))).text(
        f"P{PITCH:g} D{D_MAJOR:g}", 3.0, -0.5, combine=False, halign="center", valign="center", font="DejaVu Sans", kind="bold")
    return t.cut(label)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    f = rubber_foot()
    cq.exporters.export(f, f"{out}/eiki_ssl_rubber_foot.step")
    fp = for_print(f, FOOT_H)
    cq.exporters.export(fp, f"{out}/eiki_ssl_rubber_foot_TPU_print.stl", tolerance=0.01, angularTolerance=0.1)
    two = fp.union(fp.translate((FOOT_D_TOP + 8, 0, 0)))
    cq.exporters.export(two, f"{out}/eiki_ssl_rubber_foot_TPU_print_x2.stl", tolerance=0.01, angularTolerance=0.1)
    s = stud()
    cq.exporters.export(s, f"{out}/eiki_ssl_elevator_stud_Tr12x3_{STUD_L:.0f}mm.step")
    cq.exporters.export(s, f"{out}/eiki_ssl_elevator_stud_Tr12x3_{STUD_L:.0f}mm.stl", tolerance=0.01, angularTolerance=0.08)
    t = thread_test()
    cq.exporters.export(t, f"{out}/eiki_ssl_stud_thread_TEST_{TEST_L:.0f}mm.stl", tolerance=0.01, angularTolerance=0.08)
    for n, o in [("foot", f), ("stud", s), ("test", t)]:
        bb = o.val().BoundingBox()
        print(n, "valid", o.val().isValid(), "bbox", round(bb.xlen, 2), round(bb.ylen, 2), round(bb.zlen, 2),
              "vol cm3", round(o.val().Volume() / 1000, 2))
