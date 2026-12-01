import cadquery as cq, math
def trap_thread_rod(L, P=3.0, d_major=11.2, depth=1.6, crest_w=1.0, flank_deg=15.0, chamfer=1.0, lefthand=False):
    """Single-start trapezoidal external thread rod along +Z from z=0 to z=L."""
    R = d_major / 2; r3 = R - depth
    wr = crest_w + 2 * depth * math.tan(math.radians(flank_deg))
    H = L + 4 * P
    helix = cq.Wire.makeHelix(pitch=P, height=H, radius=r3 - 0.3, lefthand=lefthand)
    prof = cq.Workplane("XZ").polyline([(r3 - 0.3, -wr / 2 - 0.08), (r3, -wr / 2), (R, -crest_w / 2),
                                         (R, crest_w / 2), (r3, wr / 2), (r3 - 0.3, wr / 2 + 0.08)]).close()
    thread = prof.sweep(cq.Workplane("XY").add(helix), isFrenet=True).translate((0, 0, -2 * P))
    core = cq.Workplane("XY").circle(r3).extrude(H).translate((0, 0, -2 * P))
    rod = core.union(thread)
    # trim to length with chamfered lead-ins at both ends
    trim = (cq.Workplane("XZ").polyline([(0, 0), (R - chamfer + 0.01, 0), (R + 0.5, chamfer + 0.5),
                                         (R + 0.5, L - chamfer - 0.5), (R - chamfer + 0.01, L), (0, L)]).close()
            .revolve(360, (0, 0, 0), (0, 1, 0)))
    return rod.intersect(trim)
