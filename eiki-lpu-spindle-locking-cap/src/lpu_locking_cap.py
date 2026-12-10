"""Eiki 6000' Long Play Unit: spindle locking cap (replacement), smooth face.
Sized from caliper readings of an original front cap. Thread: M8 x 1.25, printed.
Print with the smooth face on the bed, threaded bore opening upward. No supports. PETG.
Run from the project folder:  python3 src/lpu_locking_cap.py
"""
import math
import cadquery as cq

# ---- outside (mm) ----
GRIP_OD   = 38.70   # across rib tips (caliper)
GRIP_H    = 12.42   # caliper
COLLAR_OD = 33.19   # caliper
COLLAR_H  = 14.5    # ruler; confirm on your cap
N_RIBS    = 12
FLUTE_R, FLUTE_DEPTH = 4.56, 1.7    # leaves ribs about 3 mm wide
BORE_DEPTH = 20.0   # from the collar end; the stud's thread is about 15 mm long
# ---- thread: M8 x 1.25 with print clearance ----
PITCH   = 1.25
T_MAJOR = 8.50      # 8.00 nominal + clearance
T_MINOR = 7.15      # 6.65 nominal + clearance
TOTAL_H = GRIP_H + COLLAR_H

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

def cap():
    b = cq.Workplane("XY").circle(GRIP_OD/2).extrude(GRIP_H).faces("<Z").edges().chamfer(0.3)
    R = GRIP_OD/2 - FLUTE_DEPTH + FLUTE_R
    for i in range(N_RIBS):
        a = math.radians(360/N_RIBS*i)
        b = b.cut(cq.Workplane("XY").center(R*math.cos(a), R*math.sin(a)).circle(FLUTE_R).extrude(GRIP_H))
    c = (cq.Workplane("XY").workplane(offset=GRIP_H).circle(COLLAR_OD/2).extrude(COLLAR_H)
         .faces(">Z").edges().chamfer(0.6))
    b = b.union(c)
    b = b.cut(thread_cutter(TOTAL_H-BORE_DEPTH, BORE_DEPTH+0.01))
    cone = (cq.Workplane("XY").workplane(offset=TOTAL_H-1.2).circle(T_MINOR/2)
            .workplane(offset=1.2).circle(T_MAJOR/2+0.6).loft())
    return b.cut(cone)

def test_ring():
    return cq.Workplane("XY").polygon(6, 18).extrude(8).cut(thread_cutter(-0.01, 8.02))

if __name__ == "__main__":
    c, t = cap(), test_ring()
    for s in (c, t):
        assert s.val().isValid()
    print("cap volume", round(c.val().Volume(), 1))
    cq.exporters.export(c, "print/lpu_locking_cap_M8.stl", tolerance=0.008, angularTolerance=0.1)
    cq.exporters.export(c, "cad/lpu_locking_cap_M8.step")
    cq.exporters.export(t, "print/M8_thread_test_ring.stl", tolerance=0.008, angularTolerance=0.1)
    cq.exporters.export(t, "cad/M8_thread_test_ring.step")
