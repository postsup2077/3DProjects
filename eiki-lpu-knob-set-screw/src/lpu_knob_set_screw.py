"""Eiki 6000' Long Play Unit: function knob set screw (replacement).
Headless M4 x 0.7 slotted grub screw, built as a mesh in four lengths.
The thread is cut 0.15 mm under nominal on diameter for print clearance.
Print upright with the slot on top. No supports. PETG.
Needs: numpy, trimesh, manifold3d.
Run from the project folder:  python3 src/lpu_knob_set_screw.py
"""
import numpy as np
import trimesh

P = 0.7                         # M4 coarse pitch, mm
CLR = 0.075                     # radial print clearance (0.15 mm on diameter)
RMAX = 2.0 - CLR                # crest radius
RMIN = 1.5705 - CLR             # root radius (M4 external minor diameter 3.141 mm)
RSHARP = 2.0 + 0.866 * P / 8 - CLR
LENGTHS = [6.5, 7.0, 7.5, 8.0]  # mm, left to right on the plate
SPACING = 8.0                   # mm between screw centres on the plate


def screw(L, slot_w=1.0, slot_d=1.5, cham=0.4, nth=96, dz=0.025):
    """One grub screw of length L, axis on Z, driver slot at the top."""
    zs = np.arange(0, L + 1e-9, dz)
    zs[-1] = L
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    Z, T = np.meshgrid(zs, th, indexing="ij")
    u = ((Z / P) - T / (2 * np.pi)) % 1.0
    t = np.abs(u - 0.5) * P
    r = np.clip(RSHARP - 1.7320508 * t, RMIN, RMAX)      # 60 degree thread form
    lim = np.minimum(Z, L - Z) + (RMIN - cham * 0.25)    # 45 degree chamfer, both ends
    r = np.minimum(r, np.maximum(lim, RMIN - cham))
    V = np.stack([r * np.cos(T), r * np.sin(T), Z], -1).reshape(-1, 3)
    nz = len(zs)
    F = []
    for i in range(nz - 1):
        a = i * nth + np.arange(nth)
        b = i * nth + (np.arange(nth) + 1) % nth
        c = a + nth
        d = b + nth
        F += np.stack([a, b, d], 1).tolist() + np.stack([a, d, c], 1).tolist()
    cb = len(V)
    ct = cb + 1
    V = np.vstack([V, [0, 0, 0], [0, 0, L]])
    for j in range(nth):
        k = (j + 1) % nth
        F.append([cb, k, j])
        F.append([ct, (nz - 1) * nth + j, (nz - 1) * nth + k])
    m = trimesh.Trimesh(V, np.array(F), process=True)
    assert m.is_watertight
    box = trimesh.creation.box([slot_w, 6, slot_d + 1])
    box.apply_translation([0, 0, L - slot_d + (slot_d + 1) / 2])
    m = m.difference(box, engine="manifold")
    assert m.is_watertight
    return m


if __name__ == "__main__":
    parts = []
    for i, L in enumerate(LENGTHS):
        m = screw(L)
        m.export(f"print/LPU_knob_setscrew_M4x{L}.stl")
        print(L, "mm:", m.bounds.round(3).tolist(), "volume", round(float(m.volume), 2), "mm3")
        p = m.copy()
        p.apply_translation([i * SPACING, 0, 0])
        parts.append(p)
    plate = trimesh.util.concatenate(parts)
    plate.export("print/LPU_knob_setscrew_M4_plate.stl")
    print("plate bodies", len(plate.split()), "size", plate.extents.round(2).tolist())
