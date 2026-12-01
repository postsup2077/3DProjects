import sys, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np, shapely.geometry as sg
sys.path.insert(0, ".")
from geom import V4
import elevator_foot_v5 as F

poly = sg.Polygon(V4["TOP"] + V4["BOT"]).union(sg.Point(0, 0).buffer(V4["BOSS_R"], 64)).union(
    sg.Point(V4["EE"], 0).buffer(V4["BOSS_R"], 64))
S, G, H, EE = V4["S"], V4["G"], V4["H"], V4["EE"]

def page(pdf, flip, title, sub):
    sy = -1 if flip else 1
    W, Hh = 11, 8.5
    fig = plt.figure(figsize=(W, Hh)); ax = fig.add_axes([0, 0, 1, 1])
    x0, y0 = -40, -120
    ax.set_xlim(x0, x0 + W * 25.4); ax.set_ylim(y0, y0 + Hh * 25.4); ax.set_aspect("equal"); ax.axis("off")
    xs, ys = poly.exterior.xy
    ax.fill(xs, [sy * y for y in ys], fc=(0.92, 0.88, 0.80), ec="k", lw=0.8)
    def hole(c, d, lab=None, dy=0, dx=0):
        c = (c[0], sy * c[1])
        ax.add_patch(Circle(c, d / 2, fc="white", ec="k", lw=0.8))
        ax.plot([c[0] - d / 2 - 2, c[0] + d / 2 + 2], [c[1]] * 2, "r", lw=0.3)
        ax.plot([c[0]] * 2, [c[1] - d / 2 - 2, c[1] + d / 2 + 2], "r", lw=0.3)
        if lab:
            ty = 46 if c[1] > 0.5 else (-40 if c[1] < -0.5 else (46 if dy > 0 else -40))
            ax.annotate(lab, c, xytext=(c[0] + dx, ty), fontsize=7, ha="center", va="center",
                        arrowprops=dict(arrowstyle="-", lw=0.4))
    up = 1  # labels above for stud side when not flipped
    hole(S, F.STUD_D, f"STUD  Ø{F.STUD_D} blind, {F.STUD_EMBED:.0f} deep from bracket face\n6 key slots, Ø{F.STUD_VENT_D} vent  X {S[0]}  Y {S[1]}", dy=sy * 42)
    ax.add_patch(Circle((G[0], sy * G[1]), F.GUIDE_CB_D / 2, fc="none", ec="0.4", lw=0.6, ls="--"))
    hole(G, F.GUIDE_D, f"GUIDE BAR  Ø{F.GUIDE_D} (M5, floats)\n"
                       f"{'floor-side' if not flip else 'far-side'} c'bore Ø{F.GUIDE_CB_D:.0f}\nX {G[0]}  Y {G[1]}",
         dy=sy * 44, dx=28)
    for i, h in enumerate(H):
        hole(h, F.H_D, f"Ø{F.H_D:.0f} clearance\nX {h[0]}  Y {h[1]}", dy=-sy * 36, dx=(-14 if i == 0 else 14))
    hole((0, 0), F.FOOT_SCREW_D, "E  foot screw\nØ3.0 pilot (M3.5)", dy=1, dx=-8)
    hole((EE, 0), F.FOOT_SCREW_D, "E'  foot screw", dy=1, dx=8)
    # dims
    yd = -58
    for x, lab in [(S[0], f"E to stud {S[0]}"), (G[0], f"E to guide bar {G[0]}"), (EE, f"E to E' {EE:.0f}")]:
        ax.annotate("", (0, yd), (x, yd), arrowprops=dict(arrowstyle="<->", lw=0.5))
        ax.text(x - 2, yd + 1.2, lab, fontsize=7, ha="right", va="bottom")
        ax.plot([x, x], [yd, -12], "k:", lw=0.3); yd -= 9
    ax.plot([0, 0], [-76, -12], "k:", lw=0.3)
    sg_d = math.dist(S, G)
    ax.annotate("", (S[0], sy * S[1]), (G[0], sy * G[1]), arrowprops=dict(arrowstyle="<->", lw=0.7, color="b"))
    ax.text((S[0] + G[0]) / 2, sy * (S[1] + G[1]) / 2 + 4, f"{sg_d:.1f}", color="b", fontsize=8, ha="center")
    # scale bar
    ax.plot([0, 100], [-98, -98], "k", lw=1.6); [ax.plot([x, x], [-101, -95], "k", lw=1) for x in (0, 100)]
    for x in range(10, 100, 10): ax.plot([x, x], [-99.5, -96.5], "k", lw=0.5)
    ax.text(50, -93, "SCALE CHECK: this bar must measure exactly 100 mm. Print at Actual size / 100%", ha="center", fontsize=7.5)
    ax.text(x0 + 8, 88, title, fontsize=10, weight="bold", va="top")
    ax.text(x0 + 8, 81, sub, fontsize=7.5, va="top")
    pdf.savefig(fig); fig.savefig(f"out/template_{'bracket' if flip else 'floor'}_preview.png", dpi=90); plt.close(fig)

with PdfPages("out/eiki_ssl_elevator_foot_v5_TEMPLATE_1to1.pdf") as pdf:
    page(pdf, False, "Eiki SSL-0 Elevator Foot 322-20401, v5 template 1:1, page 1: FLOOR SIDE",
         "Looking at the floor side (rubber-foot side), same view as your underside photo IMG_2461. "
         "All positions in mm from the E foot-screw centre\n(E = the end AWAY from the guide bar). "
         f"Body {F.BODY_T} thick, end tabs {F.TAB_T}. Blue = stud to guide-bar centre distance.")
    page(pdf, True, "Eiki SSL-0 Elevator Foot 322-20401, v5 template 1:1, page 2: BRACKET FACE",
         "Looking at the flat bracket face, the way the broken foot lies face-up on the bench (E on the left). "
         "Mirror image of page 1.\nLay the broken foot on this page to compare holes. "
         "Y values are listed as on page 1 (floor-frame) so both pages agree.")
print("ok")
