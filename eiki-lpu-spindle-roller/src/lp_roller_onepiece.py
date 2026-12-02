"""Eiki long play guide roller, KEYED, ONE-PIECE SOLID version.
Same film geometry as lp_roller.py (40 mm drum, 16.3 mm channel, edge lands, 8.1 mm square bore),
but printed as a single solid part: no glued lip ring, no hollow cup.
The top lip is flared at 45 deg so it prints without supports. Print flat-lip side on the bed.
Run: python3 lp_roller_onepiece.py OUTDIR
"""
import sys
import cadquery as cq

CH_W, LIP_T = 16.30, 1.40      # channel between lips, bed-side lip thickness
DRUM_D, LIP_D = 40.0, 48.0     # film-contact dia, bed-side lip dia
LAND_W, RELIEF = 1.8, 0.35     # edge lands, centre relief
GROOVE = (0.4, 0.3)            # (axial, radial) undercut at the bed-side lip root
SHOULDER = 0.30                # square step at the top lip root before the flare
FLARE = 2.6                    # 45 deg flare, radial = axial
RIM = 0.2                      # flat rim on the flared lip
BORE_SQ = 8.10                 # square across flats (bore gauge result)

R, RL = DRUM_D / 2, LIP_D / 2
z1 = LIP_T                     # channel start
z2 = LIP_T + CH_W              # channel end / top lip root
ztop = z2 + FLARE + RIM
rf = R + SHOULDER + FLARE
pts = [(0, 0), (RL - 0.4, 0), (RL, 0.4), (RL, z1),
       (R - GROOVE[1], z1), (R - GROOVE[1], z1 + GROOVE[0]), (R, z1 + GROOVE[0]),
       (R, z1 + LAND_W), (R - RELIEF, z1 + LAND_W + 0.35),
       (R - RELIEF, z2 - LAND_W), (R, z2 - LAND_W),
       (R, z2), (R + SHOULDER, z2), (rf, z2 + FLARE), (rf, ztop), (0, ztop)]
body = cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))
bore = cq.Workplane("XY").rect(BORE_SQ, BORE_SQ).extrude(ztop + 2).translate((0, 0, -1))
body = body.cut(bore)
# lead-in chamfers on the bore
for z, d in ((0, 1), (ztop, -1)):
    ch = (cq.Workplane("XY").workplane(offset=z).rect(BORE_SQ + 1.2, BORE_SQ + 1.2)
          .workplane(offset=d * 0.6).rect(BORE_SQ, BORE_SQ).loft())
    body = body.cut(ch)
out = sys.argv[1] if len(sys.argv) > 1 else "."
cq.exporters.export(body, f"{out}/lp_roller_KEYED_onepiece.stl", tolerance=0.01, angularTolerance=0.05)
cq.exporters.export(body, f"{out}/lp_roller_KEYED_onepiece.step")
print("width", ztop, "max dia", 2 * rf, "film centre from bed face", z1 + CH_W / 2)
