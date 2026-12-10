"""Eiki 6000' Long Play Unit: spindle locking caps (replacements), smooth face.
Two sizes, each from caliper readings of an original cap:
  SMALL = front spindle cap, BIG = rear spindle cap.
Thread on both: M8 x 1.25, printed.
Print with the smooth face on the bed, threaded bore opening upward. No supports. PETG.
Run from the project folder:  python3 src/lpu_locking_cap.py
"""
import math
import cadquery as cq

CAPS = {
    # name: outside dimensions in mm
    "SMALL_front": dict(grip_od=38.70, grip_h=12.42, collar_od=33.19, collar_h=14.5,
                        flute_r=4.56, flute_depth=1.7, face_chamfer=0.3,
                        recess_d=0.0, recess_depth=0.0),
    "BIG_rear":    dict(grip_od=43.00, grip_h=10.05, collar_od=36.04, collar_h=13.0,
                        flute_r=4.00, flute_depth=1.8, face_chamfer=0.6,
                        recess_d=27.93, recess_depth=1.5),   # recess depth is an estimate
}
N_RIBS     = 12
BORE_DEPTH = 20.0   # from the collar end; the stud's thread is about 15 mm long
# ---- thread: M8 x 1.25 with print clearance ----
PITCH   = 1.25
T_MAJOR = 8.50      # 8.00 nominal + clearance
T_MINOR = 7.15      # 6.65 nominal + clearance

def thread_cutter(z0, length):
    """Male thread shape (with clearance) to subtract from the cap."""
    rc, rm = T_MINOR/2, T_MAJOR/2
    h = rm - rc
    flat = PITCH/8
    base = flat + 2*h*math.tan(math.radians(30))
    turns_h = length + 2*PITCH
    helix = cq.Wire.makeHelix(PITCH, turns_h, rc)
    prof = (cq.Workplane("XZ").moveTo(rc-0.05, -base/2).lineTo(rm, -flat/2)
            .lineTo(rm, flat/2).lineTo(rc-0.05, base/2).close())
    ridge = prof.sweep(cq.Workplane(obj=helix), isFrenet=True)
    core = cq.Workplane("XY").circle(rc).extrude(turns_h)
    cut = core.union(ridge).translate((0, 0, z0 - PITCH))
    keep = cq.Workplane("XY").workplane(offset=z0).circle(rm+1).extrude(length)
    return cut.intersect(keep)

def cap(grip_od, grip_h, collar_od, collar_h, flute_r, flute_depth, face_chamfer, recess_d, recess_depth):
    total = grip_h + collar_h
    b = cq.Workplane("XY").circle(grip_od/2).extrude(grip_h).faces("<Z").edges().chamfer(face_chamfer)
    R = grip_od/2 - flute_depth + flute_r
    for i in range(N_RIBS):
        a = math.radians(360/N_RIBS*i)
        b = b.cut(cq.Workplane("XY").center(R*math.cos(a), R*math.sin(a)).circle(flute_r).extrude(grip_h))
    c = (cq.Workplane("XY").workplane(offset=grip_h).circle(collar_od/2).extrude(collar_h)
         .faces(">Z").edges().chamfer(0.6))
    b = b.union(c)
    mouth = total
    if recess_d:
        b = b.cut(cq.Workplane("XY").workplane(offset=total-recess_depth).circle(recess_d/2).extrude(recess_depth))
        mouth = total - recess_depth
    b = b.cut(thread_cutter(total-BORE_DEPTH, BORE_DEPTH-(total-mouth)+0.01))
    cone = (cq.Workplane("XY").workplane(offset=mouth-1.2).circle(T_MINOR/2)
            .workplane(offset=1.2).circle(T_MAJOR/2+0.6).loft())
    return b.cut(cone)

def test_ring():
    return cq.Workplane("XY").polygon(6, 18).extrude(8).cut(thread_cutter(-0.01, 8.02))

if __name__ == "__main__":
    for name, dims in CAPS.items():
        c = cap(**dims)
        assert c.val().isValid()
        print(name, "volume", round(c.val().Volume(), 1))
        cq.exporters.export(c, f"print/lpu_locking_cap_{name}_M8.stl", tolerance=0.008, angularTolerance=0.1)
        cq.exporters.export(c, f"cad/lpu_locking_cap_{name}_M8.step")
    t = test_ring()
    cq.exporters.export(t, "print/M8_thread_test_ring.stl", tolerance=0.008, angularTolerance=0.1)
    cq.exporters.export(t, "cad/M8_thread_test_ring.step")
